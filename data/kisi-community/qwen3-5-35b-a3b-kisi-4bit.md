# kisi-community/Qwen3.5-35B-A3B-kisi-4bit

## Resumen

Qwen3.5-35B-A3B-kisi-4bit es una conversion de formato del checkpoint cuantizado a 4 bits `mlx-community/Qwen3.5-35B-A3B-4bit`, que a su vez deriva del modelo base Qwen/Qwen3.5-35B-A3B. El modelo original es un transformer de tipo mixture of experts (MoE) con 35.000 millones de parametros totales, unos 3.000 millones activos por token, 256 expertos y enrutamiento top-8. La conversion la publica kisi-community y empaqueta todos los pesos, el tokenizer, la plantilla de chat, los tokens de fin de turno y la torre de vision en un unico archivo `.kisi4` de 20,4 GB (formato KISI 4.3.2).

La relevancia de esta ficha no esta en el modelo en si, sino en el formato: el archivo es una copia byte a byte del checkpoint MLX de 4 bits, con los 2090 tensores identicos (incluidos 333 tensores de vision), pero con cada tensor alineado a un limite de 64 bytes, lo que permite mapear el archivo directamente en memoria de GPU sin copias en tiempo de carga. En las mediciones del autor en un Apple M1 Max de 64 GB con el motor bihaba-serve, el tiempo de carga baja de 3,0-30,6 s a 0,24-0,30 s y la decodificacion mediana pasa de 91,7 a 95,2 tok/s, con salidas identicas en 9 de 9 ejecuciones.

El caso de uso principal es la inferencia local en Apple Silicon con bihaba-serve 1.9.5 o superior. No es un modelo nuevo ni un fine-tuning: es un cambio de contenedor sobre una cuantizacion ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture of experts (MoE), 256 expertos, top-8 |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, grupo 64 (QPACK) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.kisi4` (KISI 4.3.2), archivo unico de 20,4 GB; derivado de safetensors MLX |

Datos adicionales del archivo: SHA-256 `387d152e2779c33187076a3cb07635c6e4a6fa646d7272c41e8e805a200b4b64`; `value_root` `790ced7ad6b2330a2a95b0f1bb9c324a0a4c254c5c9680b18848eb46c916055f`; 2090 tensores copiados byte a byte, de los cuales 333 pertenecen a la torre de vision. No incluye estados de system prompt ni autotest embebido.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B es un transformer de mezcla de expertos con 256 expertos y seleccion top-8, lo que da 35B parametros totales y aproximadamente 3B activos por token. Esta ficha no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original y no aparecen en la informacion disponible.

La innovacion de esta publicacion es exclusivamente de formato. `kisi-convert` 0.3.2 (con las opciones `--visi bawa --uji-engine`) reempaqueta el checkpoint MLX en un unico `.kisi4`: pesos, escalas, sesgos, tokenizer, plantilla de chat, tokens de fin de turno y torre de vision. Cada tensor queda alineado a 64 bytes, de modo que el motor mapea el archivo directamente en memoria de GPU. El checkpoint MLX original, tal como se descarga, no esta alineado y obliga a copiar 1244 tensores en cada carga; alinear ese directorio una vez con `bihaba-serve align` elimina esas copias tambien en el formato MLX. La verificacion se realiza con `kisi-convert periksa`, que comprueba reglas de formato, SHA-256 de cada tensor, hash raiz y archivos embebidos.

## Capacidades

- Generacion de texto autoregresiva con soporte de modo thinking mediante etiquetas think, heredado del modelo base.
- Razonamiento multi-paso y resolucion de problemas, segun las capacidades del modelo Qwen3.5 original.
- Generacion de codigo y matematicas, heredada del modelo base; no hay evaluacion especifica en esta ficha.
- Tool calling y function calling: capacidad del modelo base, no verificada en esta conversion.
- Capacidades de vision: la torre de vision esta almacenada en el archivo (333 tensores), pero bihaba-serve no la ejecuta todavia desde un `.kisi4`; el uso actual es solo texto.
- Multilingue: no disponible en la informacion proporcionada.
- Inferencia local en Apple Silicon con salidas deterministas respecto al checkpoint MLX de origen en los 9 runs medidos (3 prompts x 3 modos: greedy con especulacion, greedy y muestreo con semilla, 64 tokens).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar el `.kisi4` con bihaba-serve 1.9.5+ y servir el modelo en el puerto 8090. El arranque de 0,24-0,30 s frente a 3,0-30,6 s del directorio MLX lo hace adecuado para entornos donde el modelo se reinicia con frecuencia.
- Servidores de desarrollo con arranque rapido: al mapear el archivo directamente en GPU sin copias de tensores, los ciclos de reinicio del servidor en maquinas de 64 GB de memoria unificada son casi instantaneos.
- Evaluacion reproducible de cuantizaciones: al ser copia byte a byte del checkpoint MLX, permite comparar motores de inferencia (bihaba-serve frente a MLX) sin que las diferencias de formato contaminen los resultados.
- Despliegue de un MoE de 35B en un unico equipo: con 20,4 GB de archivo y unos 3B parametros activos por token, cabe en un M1 Max de 64 GB con margen para el contexto y el resto del sistema.
- Pipeline de generacion de texto por lotes en local: 95,2 tok/s medianos en decodificacion sobre M1 Max permiten procesar tareas de resumen, clasificacion o generacion de codigo sin depender de API externa.
- Archivo y distribucion de modelos: un solo archivo con pesos, tokenizer, plantilla de chat y tokens de fin de turno simplifica la distribucion y la verificacion de integridad mediante SHA-256.
- Base para futuras capacidades multimodales: la torre de vision ya esta en el archivo, por lo que cuando bihaba-serve la soporte desde `.kisi4` no hara falta reconvertir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos medidos son de rendimiento del motor en Apple M1 Max (64 GB) con bihaba-serve 1.9.6.dev1 (misma ruta Qwen3.5 que 1.9.5), 3 prompts x 3 modos, 64 tokens:

| Metrica | Directorio MLX (descargado) | Este `.kisi4` |
|---|---|---|
| Tokens generados | — | Identicos en 9/9 ejecuciones |
| Tensores copiados al cargar | 1244 | 0 |
| Tiempo de carga | 3,0-30,6 s | 0,24-0,30 s |
| Decodificacion (mediana) | 91,7 tok/s | 95,2 tok/s |

## Requisitos de hardware

- VRAM/memoria: el archivo ocupa 20,4 GB; el autor indica que se necesita memoria para un modelo de 20 GB. En Apple Silicon se usa memoria unificada.
- GPU recomendadas: Apple M1 Max de 64 GB es la plataforma medida. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos de ejecucion en GPU NVIDIA o AMD; el motor bihaba-serve es exclusivo de Apple Silicon.
- Despliegue: bihaba-serve 1.9.5 o superior en Apple Silicon. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: carga de 0,24-0,30 s y decodificacion mediana de 95,2 tok/s en M1 Max de 64 GB; no se proporcionan datos de prefill ni de latencia por peticion.
- Almacenamiento: 20,4 GB para el archivo unico, mas el espacio temporal durante la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-kisi-4bit (este) | 35B totales, ~3B activos | no disponible | `.kisi4` unico, 20,4 GB | Apache 2.0 | Solo Apple Silicon con bihaba-serve; vision almacenada pero no ejecutable |
| mlx-community/Qwen3.5-35B-A3B-4bit | 35B totales, ~3B activos | no disponible | Directorio MLX (safetensors) | Apache 2.0 | Mismos pesos; carga mas lenta si no se alinea; ecosistema MLX |
| Qwen/Qwen3.5-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Pesos originales | Apache 2.0 | Sin cuantizar; requiere mucho mas hardware |

## Limitaciones y advertencias

- Solo texto por ahora: la torre de vision esta en el archivo, pero bihaba-serve no la ejecuta desde un `.kisi4`.
- Dependencia de plataforma: requiere Apple Silicon y bihaba-serve 1.9.5 o superior; no hay ruta de despliegue para GPU NVIDIA, AMD ni CPU.
- El autotest embebido no cubre este modelo: el autotest del convertidor solo cubre Qwen3.5 densos de hasta 4B parametros.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en esta ficha; deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 se hereda del modelo original; los terminos completos estan en Qwen/Qwen3.5-35B-A3B.
- El modelo no aporta mejoras de calidad respecto al checkpoint MLX: cualquier diferencia de comportamiento debe atribuirse al motor, no a la conversion.
- La fecha de creacion indicada (18 de diciembre de 2026) y el uso de bihaba-serve 1.9.6.dev1 en las mediciones implican que parte del ecosistema es muy reciente; conviene verificar versiones antes de desplegar en produccion.
- El archivo debe verificarse con `kisi-convert periksa` y con el SHA-256 indicado antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/kisi-community/Qwen3.5-35B-A3B-kisi-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Checkpoint MLX de origen: https://huggingface.co/mlx-community/Qwen3.5-35B-A3B-4bit
- Motor bihaba-serve: https://github.com/boybarley/bihaba-serve
- Convertidor kisi-convert: https://github.com/boybarley/kisi-convert
