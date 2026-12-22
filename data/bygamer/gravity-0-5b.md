# ByGamer/gravity-0.5b

## Resumen

Gravity 0.5B es un modelo de lenguaje de tipo byte-level entrenado desde cero por el usuario ByGamer con el framework propio `gravity`. Utiliza el bloque Kimi K3, que combina atencion KDA (Kimi Delta Attention) con una mezcla de expertos latente y activacion SiTU-GLU, y prescinde de tokenizador: opera directamente sobre bytes (vocabulario de 256 simbolos) con atencion NoPE (sin posiciones aprendidas) y una ventana de contexto de 256 bytes.

Con 496,9 millones de parametros totales, el modelo se publica como base para fine-tuning mas que como asistente listo para produccion. El autor advierte explicitamente que el entrenamiento es escaso para su tamano (328 millones de bytes vistos en 80.000 pasos sobre una Colab L4) y que, aunque escribe espanol fluido, tiende a inventar contenido. Su interes tecnico radica en la combinacion de byte-level, MoE latente y cuantizacion int8 nativa con multiplicacion entera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KDA (K3) + MoE latente, 16 capas, `d_model` 1024, 32 cabezas KDA x 32 |
| Parametros totales | 496,9 M |
| Parametros activos | no disponible (MoE con 48 expertos, top-2, experto compartido `d_ff` 2048) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | int8 con escala por tensor (por defecto); int4 opcional via `GRAVITY_CUANT=q4` |
| Idiomas soportados | espanol, ingles |
| Licencia | MIT |
| Formato de pesos | `.npz` (`gravity-05b.npz`, 422 MB) |

## Arquitectura y entrenamiento

El modelo emplea un transformer de 16 capas con atencion KDA (Kimi Delta Attention) y sin posiciones aprendidas (NoPE). La capa de mezcla de expertos es latente: 48 expertos con top-2, dimension latente 256, `d_ff` 512 por experto y un experto compartido de `d_ff` 2048, con balanceo sin perdida al estilo DeepSeek V3. El vocabulario es de 256 bytes, sin tokenizador, lo que elimina el coste de tokenizacion pero limita la eficiencia por secuencia.

El entrenamiento se realizo en PyTorch bf16 durante 80.000 pasos con lotes de 16 x 256 bytes, es decir, 328 millones de bytes totales, con tasa de aprendizaje 3e-4 y decaimiento coseno, sobre una GPU Colab L4. Los datos incluyen texto abierto en espanol e ingles (Wikipedia, Cosmopedia, SmolTalk, GSM8K, FineMath, dialogos de codigo, OpenAssistant, Aya), unas 324.000 conversaciones generadas y *Don Quijote* con texto moderno al final. La perdida de validacion reportada es de 1,719 bits/byte.

## Capacidades

- Generacion de texto en espanol e ingles a nivel de byte.
- Razonamiento basico y respuesta a preguntas de opcion multiple (72 % en el examen propio de 40 preguntas).
- Conversacion multi-turno basicamente, aunque limitada por la ventana de 256 bytes.
- Capacidad de continuar el entrenamiento mediante `gravity.torch_train --resume`.
- Inferencia con pesos int8 en RAM y multiplicacion entera, con opcion int4.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Fine-tuning como base para modelos especializados en espanol: al ser un modelo pequeno con licencia MIT y pesos int8, sirve como punto de partida para ajuste en tareas concretas de dominio con recursos limitados.
- Investigacion en arquitecturas byte-level y MoE latente: permite reproducir y experimentar con el bloque Kimi K3 y el balanceo sin perdida de DeepSeek V3 en un entorno de bajo coste.
- Experimentos de cuantizacion entera: el soporte nativo int8/int4 con multiplicacion entera lo hace adecuado para estudiar inferencia de bajo consumo en CPU.
- Generacion de texto creativo en espanol de dominio acotado: aunque alucina, su fluidez permite usarlo en tareas de continuacion de texto con supervision humana.
- Educacion y demos: su tamano reducido (422 MB) facilita desplegarlo en portatiles y entornos docentes para ilustrar el funcionamiento de un LLM desde cero.
- Prototipado de pipelines de entrenamiento: el script `gravity.torch_train` y el formato `.npz` simplifican la iteracion sobre datos y hiperparametros en GPUs consumer.

## Benchmarks y rendimiento

El autor publica un examen propio de 40 preguntas de opcion multiple (`scripts/examen.py`), donde el azar es el 50 % y cada pregunta vale 2,5 puntos, de modo que diferencias inferiores a unos 8 puntos son ruido.

| Modelo | Parametros | Examen |
|---|---|---|
| `gravity.npz` | 0,8 M | 65 % |
| `gravity-d512.npz` | 37 M | 70 % |
| Gravity 0.5B | 497 M | 72 % (conocimiento 100 %, matematicas 38 %, logica 62 %, sentido comun 50 %, conversacion 100 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos int8 ocupan 422 MB; con activaciones y KV cache para 256 bytes de contexto, la inferencia cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una Colab L4 y recomienda GPU frente a CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1650, RTX 3060, RTX 4090, etc.).
- Despliegue: el flujo oficial es clonar el repositorio `gravity` y ejecutar `python -m gravity --chat`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU de portatil genera solo unos pocos bytes por segundo; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gravity 0.5B | 496,9 M | 256 bytes | MIT | Hugging Face + repo GitHub |
| `gravity-d512.npz` (mismo autor) | 37 M | no disponible | MIT | repo GitHub |
| `gravity.npz` (mismo autor) | 0,8 M | no disponible | MIT | repo GitHub |

No se dispone de comparativas con modelos externos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce que el modelo tiene pocos datos de entrenamiento para su tamano y que "a menudo inventa cosas"; no es fiable para datos factuales sin verificacion.
- La ventana de contexto de 256 bytes es muy corta: no admite documentos largos ni conversaciones extensas.
- El rendimiento en matematicas (38 %) y sentido comun (50 %) es bajo, cercano al azar en este ultimo caso.
- Al operar a nivel de byte, la generacion es lenta y el coste por token es mayor que con tokenizadores subword.
- Solo soporta espanol e ingles.
- Aunque la licencia MIT permite uso comercial, la calidad del modelo hace desaconsejable su uso en produccion sin fine-tuning y evaluacion previas.
- No hay integracion con frameworks estandar de inferencia, lo que anade friccion al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ByGamer/gravity-0.5b
- Repositorio GitHub: https://github.com/ByGamer01/gravity
