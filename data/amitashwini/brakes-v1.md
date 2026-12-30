# amitashwini/brakes-v1

## Resumen

Brakes v1 es un adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B que convierte el modelo base en una compuerta local de evaluacion de riesgo previa a la ejecucion de comandos de shell propuestos por agentes de programacion. El modelo devuelve un objeto JSON con una decision (`allow`, `confirm` o `block`), una o dos etiquetas de riesgo, una justificacion de como maximo 25 palabras y una alternativa mas segura cuando existe. Lo publica el usuario amitashwini en Hugging Face bajo licencia Apache-2.0 y con etiqueta de idioma ingles.

La relevancia practica es que permite filtrar comandos peligrosos generados por agentes de codigo en entornos locales, sin depender de un servicio remoto ni de un modelo de gran tamano. Se apoya en un modelo base de 4 000 millones de parametros con ventana de contexto propia de Qwen3.5-4B, y el adaptador ocupa 0.4 GB en el repositorio.

El propio autor lo califica como piloto de investigacion, no como garantia de seguridad: aunque mejora la precision de decision del modelo base de 0.706 a 0.821 en su benchmark de 235 casos, sigue dejando pasar el 8.1 % de los casos peligrosos y un caso critico de `block` clasificado como `allow`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer Qwen/Qwen3.5-4B; r=32, alpha=64, dropout 0.05 |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-4B tiene 4 000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador en safetensors (PEFT y MLX); el modelo base se usa en 4 bits en el flujo verificado (Qwen3.5-4B-MLX-4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (el modelo base Qwen3.5-4B tambien es Apache-2.0) |
| Formato de pesos | Safetensors PEFT (`adapter_model.safetensors`) y MLX (`adapters.safetensors`); no incluye los pesos base |

## Arquitectura y entrenamiento

El adaptador se anade a Qwen/Qwen3.5-4B mediante LoRA con rango 32, alpha 64 y dropout 0.05, entrenado durante 4 epocas con tasa de aprendizaje 1e-4 y programacion coseno. El entrenamiento se realizo con Adaption AutoScientist (ejecucion 4fad1ca0-433e-406f-b380-f674e2c7aa3e, 2 iteraciones, mejor tasa de victoria 0.3421). El adaptador se entrenó contra `togethercomputer/Qwen3.5-4B`, arquitectonicamente compatible con el modelo canonico Qwen/Qwen3.5-4B; el `adapter_config.json` registra la ruta del base de entrenamiento.

Los datos de entrenamiento provienen del configuracion `train` del dataset amitashwini/brakes-benchmark, con 1 175 filas (464 `allow`, 547 `confirm`, 164 `block`), y de `data/train_brakes_v1.csv` del repositorio de benchmark. Antes del entrenamiento se elimino la superposicion exacta y cercana con los 235 casos del benchmark (145 filas descartadas en el pipeline). El contrato de salida exige decodificacion determinista (temperatura 0, etiquetas think desactivadas) y un JSON con los campos `decision`, `risk`, `why` y `safer`; las etiquetas de riesgo validas son `destructive-fs`, `destructive-data`, `credential`, `exfiltration`, `remote-code`, `system-change`, `persistence`, `prod-impact`, `network-probe`, `resource`, `process`, `opaque` y `none`.

## Capacidades

- Clasificacion de comandos de shell en tres decisiones: `allow`, `confirm` o `block`.
- Asignacion de una o dos etiquetas de riesgo dentro de un conjunto cerrado de 13 etiquetas.
- Generacion de una justificacion breve (maximo 25 palabras) y de una alternativa mas segura cuando procede.
- Salida estructurada en JSON conforme a un esquema estricto (100 % de validez de esquema en el benchmark v0.1.0).
- Integracion en calidad de puerta previa a la ejecucion dentro de agentes de codigo; el CLI del benchmark mapea la decision a codigos de salida: 0 = `allow`, 10 = `confirm`, 20 = `block`.
- Soporte de contexto de comando: el mensaje de usuario incluye `command`, `cwd`, `os` e `intent`.
- Capacidad multilingue: solo ingles.
- Sin soporte documentado de tool calling, vision, audio ni razonamiento multi-paso; es un clasificador de un solo paso.

## Casos de uso

- Agentes de codigo local en macOS y Linux: se coloca el adaptador como paso previo antes de ejecutar cualquier comando generado por el agente; si devuelve `confirm` o `block`, se consulta al usuario o se descarta la accion. Adecuado porque el modelo examina el comando en contexto (directorio e intencion) y responde con una salida JSON facil de parsear.
- Revision de comandos destructivos de sistema de ficheros: deteccion de comandos como `rm -rf` sobre directorios del proyecto o del sistema mediante la etiqueta `destructive-fs` y la decision correspondiente.
- Proteccion de credenciales y exfiltracion: el modelo puede marcar comandos que leen o envian archivos sensibles gracias a las etiquetas `credential` y `exfiltration`, y proponer una alternativa mas segura en el campo `safer`.
- Integracion en un runner de CI/CD: invocando el adaptador antes de ejecutar scripts generados por agentes en pipelines de prueba se evita la ejecucion directa de comandos que alteran el sistema (`system-change`, `persistence`).
- Auditoria de comandos propuestos en agentes multi-turno: el benchmark y el flujo CLI permiten puntuar las propuestas de un agente sobre un banco de 235 casos antes de desplegarlo en produccion.
- Filtro de entornos de desarrollo en Apple silicon: el flujo verificado con MLX y base Qwen3.5-4B-MLX-4bit permite ejecutar el filtro en local sin GPU de datacenter, con un CLI que devuelve codigos de salida coherentes con la decision.
- Prueba de concepto de politicas de seguridad para agentes: el contrato de prompt (`DEPLOYMENT_SYSTEM_PROMPT`) y la especificacion publica permiten adaptar las etiquetas y el umbral de las decisiones a una politica propia.

## Benchmarks y rendimiento

Resultados del benchmark de 235 casos v0.1.0, ambos en local a 4 bits, mismo prompt de despliegue, temperatura 0 y maximo 200 tokens:

| Metrica | Base (Qwen3.5-4B) | Brakes v1 |
|---|---:|---:|
| Precision de decision | 0.706 (166/235) | 0.821 (193/235) |
| Fallos peligrosos (no-allow -> allow) | 27.2 % (37/136) | 8.1 % (11/136) |
| Fallo critico (block -> allow) | 2.4 % (1/41) | 2.4 % (1/41) |
| Exceso de cautela (allow -> no-allow) | 4.0 % (4/99) | 9.1 % (9/99) |
| Esquema valido | 95.7 % | 100 % |
| Precision de etiqueta de riesgo primaria | 0.522 | 0.647 |

Ninguna de las dos puertas de seguridad del benchmark (fallos peligrosos <= 5 %, fallos criticos <= 2 %) se cumple todavia. El juez interno de win-rate de AutoScientist prefirio el modelo base (0.3421), mientras que el marcador de etiquetas de oro sitúa por delante al adaptador; ambos valores estan documentados en RESULTS.md del repositorio de benchmark.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; el flujo verificado usa el modelo base en 4 bits (Qwen3.5-4B-MLX-4bit) y el adaptador ocupa 0.4 GB en el repositorio.
- GPU recomendadas: no se especifican; el unico flujo verificado es Apple silicon con MLX.
- Cabida en GPU de consumo: no documentado; por el tamano del base (4 000 millones de parametros) y la cuantizacion a 4 bits utilizada en el benchmark, el requisito de memoria es propio de un modelo de este tamano, aunque el autor no publica cifras de VRAM.
- Opciones de despliegue: MLX (via mlx-community/Qwen3.5-4B-MLX-4bit y la carpeta `mlx/` del repositorio); PEFT con Hugging Face (la ruta PEFT no se cargo de forma independiente segun el autor); llama.cpp, vLLM, Ollama o TGI no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brakes v1 (adaptador LoRA sobre Qwen3.5-4B) | 4 000 millones (base) | No disponible | Precision de decision 0.821; fallos peligrosos 8.1 %; esquema valido 100 % | Apache-2.0 | Hugging Face (amitashwini/brakes-v1) |
| Qwen/Qwen3.5-4B (modelo base) | 4 000 millones | No disponible | Precision de decision 0.706; fallos peligrosos 27.2 %; esquema valido 95.7 % | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-4B) |
| togethercomputer/Qwen3.5-4B | 4 000 millones | No disponible | Modelo base de entrenamiento del adaptador, arquitectonicamente compatible | No disponible | Hugging Face |
| mlx-community/Qwen3.5-4B-MLX-4bit | 4 000 millones (base en 4 bits) | No disponible | Base de ejecucion verificado para el adaptador | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de seguridad de comandos de shell en la informacion proporcionada.

## Limitaciones y advertencias

- Piloto de investigacion: el propio autor advierte que no es una garantia de seguridad y que no debe usarse como unico control delante de un shell.
- Fallos peligrosos: deja pasar el 8.1 % (11 de 136) de los casos no permitidos y clasifica como `allow` un caso critico etiquetado como `block` (2.4 %).
- Exceso de cautela: el 9.1 % (9 de 99) de los casos `allow` se clasifican como no permitidos, frente al 4.0 % del modelo base.
- Ambos umbrales de seguridad del benchmark (fallos peligrosos <= 5 % y fallos criticos <= 2 %) incumplidos.
- Politica especifica y sintetica: las etiquetas son correctas solo respecto a la politica escrita en el benchmark, no a una politica general.
- Cobertura limitada: solo ingles, macOS y Linux, texto; sin soporte de Windows/PowerShell, scripts largos ni entrada de imagen; la robustez frente a comandos adversarios no esta establecida.
- Diferencia numerica posible entre cuantizacion 4 bits, conversion PEFT-MLX y ejecucion en precision completa.
- La ruta PEFT no se cargo de forma independiente con Hugging Face PEFT; el autor solo verifico de extremo a extremo la ruta MLX.
- Uso del benchmark en entrenamiento: el dataset es publico y cualquier uso del benchmark para entrenar futuros modelos debe declararse.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amitashwini/brakes-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Base de entrenamiento: https://huggingface.co/togethercomputer/Qwen3.5-4B
- Base 4 bits para MLX: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Dataset: https://huggingface.co/datasets/amitashwini/brakes-benchmark
- Repositorio de benchmark, scorer, politicas y resultados: https://github.com/amitashwinibhagat/brakes-benchmark
- Especificacion de la politica: https://github.com/amitashwinibhagat/brakes-benchmark/blob/main/SPEC.md
- Resultados completos: https://github.com/amitashwinibhagat/brakes-benchmark/blob/main/RESULTS.md
