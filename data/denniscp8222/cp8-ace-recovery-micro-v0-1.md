# Denniscp8222/CP8-ACE-Recovery-Micro-v0.1

## Resumen

CP8-ACE-Recovery-Micro-v0.1 es un modelo de lenguaje de 14,36 millones de parametros entrenado desde cero por Dennis M. Christie (proyecto CP8) como checkpoint de reconstruccion bootstrap para el proyecto ASIN-HHC / CP8 / ACE. Se trata de un transformer decoder-only de nivel de byte (byte-level), sin tokenizador, con un vocabulario de 256 simbolos que corresponden directamente a bytes crudos. Su proposito no es competir con modelos de proposito general, sino servir como artefacto de recuperacion y verificación de un pipeline de entrenamiento propio.

El modelo destaca por su transparencia extrema: el autor publica la semilla de inicializacion (428), los hashes SHA-256 del corpus y de los pesos, el log de perdida paso a paso y un registro de verificacion local (carga de checkpoint y forward pass correctos, logits finitos de forma [1, 15, 256]). Esta orientado a la reproducibilidad y a la trazabilidad del proceso de entrenamiento mas que a la utilidad practica como generador de texto.

Es relevante ahora como ejemplo de publicacion de checkpoints experimentales con grados de evidencia explicitos (E1_LOCAL_BOOTSTRAP) y como caso de estudio de entrenamiento from-scratch a muy baja escala. No es un modelo apto para produccion ni para conversacion coherente: con solo 80 pasos de entrenamiento y un contexto de 192 bytes, su salida es texto fragmentario con la textura del corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de byte (byte-level) |
| Parametros totales | 14.356.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de precision completa) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 57.432.504 bytes, Git LFS) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con vocabulario de 256 bytes (sin tokenizador), dimension de modelo d_model = 384, 8 cabezas de atencion, 8 capas, dimension feed-forward d_ff = 1536 y cabeza de salida atada a la embedding de entrada (tied output head). Se inicializo de forma determinista con semilla 428 y se entreno desde cero, sin modelo base. La configuracion completa de hiperparametros esta en config.json.

El entrenamiento utilizo un corpus de recuperacion del proyecto ASIN-HHC/CP8/ACE/HOS (contenido redactado) mas una semilla de gobernanza curada, con un total de 80 pasos, tamano de lote 4 y tasa de aprendizaje 3e-4. La perdida descendio de 5,468 a 3,023 durante la ejecucion, segun training_log.csv. El corpus tiene hash SHA-256 5fd2c072a17ce6659cb618d27d90ce93c3153d2d533af745b1b0e8c868ec9615 y los pesos 11297bcb6bd88f3f1436be063efd30711b01258c849e6b1f40cdcb4f71795305. La generacion se condiciona con el prefijo convencional "CP8|ACE| " seguido del texto del prompt; inference.py anade el prefijo automaticamente si falta. No se documenta uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto a nivel de byte condicionada por prefijo, con salida fragmentaria y con la textura del corpus de entrenamiento.
- No dispone de tokenizador: procesa y genera bytes crudos, lo que tecnicamente permite cualquier secuencia de bytes, aunque el modelo solo ha visto el corpus de recuperacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card; sin evaluacion multilingue.
- Modo thinking, vision o audio: no disponible.
- Capacidad de verificacion: incluye inference.py con backend primario en torch y fallback en numpy, y registros VERIFICATION.json y MODEL_STATUS.json para trazabilidad.

## Casos de uso

- Verificacion de pipelines de entrenamiento from-scratch: sirve como checkpoint de referencia para comprobar que un pipeline propio carga pesos, ejecuta el forward pass y produce logits finitos con la forma esperada.
- Reproducibilidad de experimentos: al publicar semilla, hashes y log de perdida, permite replicar el entrenamiento y contrastar resultados paso a paso.
- Docencia sobre arquitecturas transformer minimas: con 14,36 M de parametros y 8 capas resulta manejable para explicar attention, embeddings atadas y decodificacion a nivel de byte en un entorno controlado.
- Pruebas de infraestructura de inferencia: su tamano reducido (0,1 GB de repo) permite validar despliegues con llama.cpp, numpy o torch sin coste de GPU significativo.
- Auditoria de procedencia de datos: los hashes del corpus y de los pesos permiten trazar que datos se usaron y verificar integridad en entornos de investigacion.
- Estudio de curvas de perdida a baja escala: el training_log.csv con 80 pasos facilita analizar el comportamiento inicial del descenso de perdida en modelos muy pequenos.
- Base para experimentos de escalado controlado: puede servir como punto de partida para comparar configuraciones (d_model, capas, pasos) dentro del mismo proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento, que descendio de 5,468 a 3,023 en 80 pasos. No hay evaluacion en held-out, MMLU, HumanEval, GSM8K ni ninguna otra prueba estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (14,36 M de parametros, ~57 MB de pesos); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien ejecutable en CPU, dado el tamano.
- Cabe en consumer GPU: si, en cualquier modelo moderno (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: inference.py incluido (torch primario, numpy como fallback); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia muy baja en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (checkpoints de recuperacion bootstrap a nivel de byte de ~14 M de parametros entrenados desde cero).

## Limitaciones y advertencias

- No es el binario historico CP8 no recuperado, sino un checkpoint de reconstruccion entrenado de nuevo.
- Es un modelo bootstrap pequeno, no la planeada release publica de 124 M de parametros.
- La reproduccion independiente y la evaluacion en held-out siguen pendientes.
- El corpus reconstruido debe pasar una revision final de privacidad y licencias antes de una release publica de entrenamiento.
- El grado de evidencia es E1_LOCAL_BOOTSTRAP: verificado localmente por el responsable, aun no reproducido de forma independiente.
- Con solo 80 pasos de entrenamiento, la salida es texto fragmentario, no conversacion coherente; el propio autor lo advierte.
- Riesgo de alucinacion alto: las generaciones deben tratarse como artefactos de un experimento de recuperacion, no como afirmaciones facturadas.
- Sesgos conocidos: no documentados, pero derivados del corpus de recuperacion del proyecto, que no es publico.
- Limitacion de contexto severa: 192 bytes, insuficiente para cualquier tarea conversacional o de documento.
- Restricciones de licencia: MIT permite uso comercial, pero la calidad y la procedencia del corpus hacen desaconsejable cualquier uso en produccion.
- No hay garantia de soporte ni mantenimiento del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Denniscp8222/CP8-ACE-Recovery-Micro-v0.1
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
