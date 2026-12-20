# Denniscp8222/CP8-ACE-Recovery-Micro-v0.1

## Resumen

CP8-ACE-Recovery-Micro-v0.1 es un modelo de lenguaje experimental de 14,36 millones de parámetros desarrollado por Dennis M. Christie (proyecto CP8 / ASIN-HHC / ACE). Se trata de un transformer decoder-only a nivel de byte, entrenado desde cero (sin modelo base) como checkpoint de reconstrucción inicial ("bootstrap") del corpus de recuperación del proyecto. No es un modelo de propósito general: es un artefacto de investigación con fines de reconstrucción y verificación.

La arquitectura emplea un vocabulario de 256 bytes sin tokenizador, con una longitud de contexto de 192 bytes, `d_model` de 384, 8 cabezas de atención, 8 capas y `d_ff` de 1536. El entrenamiento se limitó a 80 pasos con un batch size de 4 y una tasa de aprendizaje de 3e-4, lo que redujo la pérdida de 5,468 a 3,023. El autor declara explícitamente que la salida es texto fragmentario con textura de corpus, no conversación coherente.

Su relevancia es acotada y documental: sirve como evidencia verificable de un proceso de recuperación de proyecto (grado de evidencia E1_LOCAL_BOOTSTRAP), no como herramienta de producción. Se publica bajo licencia MIT y en formato safetensors fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de byte (from-scratch, sin modelo base) |
| Parametros totales | 14.356.224 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 bytes (vocabulario de 256 bytes, sin tokenizador) |
| Tipos de cuantizacion | No disponible (solo se publica fp32; no existe exportación cuantizada) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32, 57.432.504 bytes) |

Hiperparámetros adicionales: `d_model` 384, 8 cabezas de atención, 8 capas, `d_ff` 1536, cabeza de salida atada al embedding de tokens, semilla 428.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only operando sobre bytes crudos (vocabulario de 256, sin tokenizador), inicializado de forma aleatoria determinista con semilla 428. La cabeza de salida está atada al embedding de entrada. Los hiperparámetros completos están en `config.json`.

El entrenamiento se realizó sobre un corpus de recuperación del proyecto ASIN-HHC/CP8/ACE/HOS (redactado) más una semilla de gobernanza curada. Se ejecutaron 80 pasos con batch size 4 y learning rate 3e-4, con una pérdida que pasó de 5,468 a 3,023 (registrada en `training_log.csv`). El corpus tiene SHA-256 `5fd2c072a17ce6659cb618d27d90ce93c3153d2d533af745b1b0e8c868ec9615` y los pesos `11297bcb6bd88f3f1436be063efd30711b01258c849e6b1f40cdcb4f71795305`. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto a nivel de byte condicionada al prefijo de corpus `CP8|ACE| ` (que `inference.py` añade automáticamente si falta).
- Continuación de texto con textura de corpus, con salidas fragmentarias dado el escaso entrenamiento (80 pasos).
- Verificación local de carga de checkpoint y forward pass: PASS, logits de forma [1, 15, 256], logits finitos, pesos atados restaurados (self-loss 4,335977077484131 en la sonda de verificación).
- No se declaran capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá del inglés.
- No se declara modo de pensamiento ni etiquetas think.

## Casos de uso

- Verificación de pipelines de carga de checkpoints: el modelo permite comprobar que un entorno PyTorch o el fallback de NumPy cargan correctamente un safetensors de 55 MiB y ejecutan un forward pass con logits finitos.
- Reproducción de experimentos de entrenamiento from-scratch: sirve como caso de referencia para validar scripts de entrenamiento a nivel de byte con vocabulario de 256 y contexto de 192.
- Auditoría de procedencia y trazabilidad: los ficheros `MODEL_STATUS.json`, `VERIFICATION.json` y `training_log.csv` permiten auditar el proceso de reconstrucción y el grado de evidencia E1_LOCAL_BOOTSTRAP.
- Pruebas de infraestructura en CPU: al ejecutarse en cualquier CPU con ≥512 MB de RAM libre y sin GPU, es útil para validar entornos de inferencia mínimos o el fallback de NumPy.
- Investigación sobre modelos byte-level de contexto corto: permite estudiar el comportamiento de transformers pequeños sin tokenizador en tareas de continuación de texto.
- Docencia y demostración de límites de entrenamiento: con 80 pasos y pérdida final de 3,023, ilustra de forma medible la diferencia entre un checkpoint bootstrap y un modelo funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no existen puntuaciones de benchmark para este modelo y que no se han realizado mediciones de throughput. El único dato de rendimiento verificado es la sonda local: self-loss 4,335977077484131 con logits de forma [1, 15, 256].

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está pensado para CPU.
- RAM necesaria: ≥512 MB libres para el safetensors fp32 (55 MiB).
- GPU recomendadas: no se usa ni se necesita GPU; no hay requisitos de GPU documentados.
- Cabe en cualquier consumer GPU y en CPU; no aplica selección de GPU.
- Opciones de despliegue: PyTorch (verificado) y fallback de NumPy incluido en `inference.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos (NOT MEASURED según la model card).
- Ajustes del runner: `--temperature` (por defecto 0,8), `--n-tokens` (por defecto 110) y `--seed` (por defecto 428).

## Comparativa con modelos similares

No disponible. La model card no proporciona comparativas con otros modelos y no se dispone de datos de benchmarks que permitan contrastarlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint de reconstrucción entrenado de nuevo, no el binario histórico CP8 de 2025: esos pesos nunca se recuperaron (`historical_checkpoint_recovered: false`).
- Es un modelo bootstrap pequeño, no la versión pública planificada de 124M.
- Con solo 80 pasos de entrenamiento, la salida es texto fragmentario con textura de corpus, no conversación coherente; no debe tratarse como fuente de afirmaciones factuales.
- La reproducción independiente y la evaluación en held-out están pendientes.
- El corpus reconstruido requiere una revisión final de privacidad y licencias antes de una publicación de entrenamiento pública.
- Grado de evidencia E1_LOCAL_BOOTSTRAP: verificado localmente por el responsable, no reproducido de forma independiente.
- Contexto muy limitado (192 bytes) y vocabulario exclusivamente en inglés a nivel de byte.
- Licencia MIT: permite uso comercial, pero el autor no hace ninguna declaración de capacidad más allá de los hechos de verificación.
- No se han medido latencia ni throughput, por lo que no hay garantías de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denniscp8222/CP8-ACE-Recovery-Micro-v0.1
- Registro de recuperación CP8: https://asin-hhc.org/cp8-recovery-record
- Índice de modelos del conjunto CP8: https://asin-hhc.org/models
