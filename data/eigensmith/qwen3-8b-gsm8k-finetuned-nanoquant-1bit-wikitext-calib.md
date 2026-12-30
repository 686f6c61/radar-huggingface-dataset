# eigensmith/Qwen3-8B-GSM8K-finetuned-NanoQuant-1bit-wikitext-calib

## Resumen

Se trata de una cuantizacion experimental en 1 bit del modelo `eigensmith/Qwen3-8B-GSM8K-finetuned`, que a su vez es un ajuste fino de Qwen3-8B (8.000 millones de parametros) sobre el conjunto de datos GSM8K. El autor, eigensmith, aplica NanoQuant, la tecnica de cuantizacion de Samsung Labs disponible bajo Apache-2.0, en su configuracion de 1 bit, obteniendo 0,99 bits por peso del decodificador; los embeddings y la cabeza de salida se mantienen en 16 bits. La calibracion se realizo con WikiText, 128 muestras de 2.048 tokens y semilla 0.

El resultado es un repositorio de 3,4 GB (3,35 GB calculados a partir de los recuentos de bits) que, segun el propio autor, falla en aritmetica de primaria: obtiene un 0,2 % en GSM8K en modo estricto y un 2,1 % en modo flexible. El modelo se publica para que el resultado pueda comprobarse, no para su uso en produccion. Su relevancia es, por tanto, metodologica: documenta el comportamiento de una cuantizacion extremadamente agresiva sobre un modelo afinado en razonamiento matematico.

No se dispone de informacion sobre la arquitectura interna de Qwen3-8B mas alla de lo que implica su nombre y su base, ni sobre el proceso de entrenamiento del ajuste fino intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-8B), no disponible en detalle en la model card |
| Parametros totales | 8.000 millones (base Qwen3-8B); efectivos tras cuantizacion 1 bit: 0,99 bits por peso del decodificador, embeddings y cabeza de salida en 16 bits |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-8B, no confirmada) |
| Tipos de cuantizacion | 1 bit (configuracion NanoQuant de 0,99 bits por peso), con embeddings y cabeza en 16 bits |
| Idiomas soportados | ingles (segun la etiqueta `language: [en]`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere script `load_nanoquant.py`; `AutoModelForCausalLM.from_pretrained` no funciona) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros, afinado sobre GSM8K por el mismo autor (`eigensmith/Qwen3-8B-GSM8K-finetuned`). Sobre ese ajuste fino se aplica NanoQuant (Samsung Labs, Apache-2.0) en su ajuste de 1 bit, que comprime los pesos del decodificador a 0,99 bits por parametro. La calibracion se realizo con WikiText, 128 muestras de 2.048 tokens, con semilla 0.

No se dispone de datos sobre el numero de tokens de entrenamiento del ajuste fino, la composicion del dataset ni el uso de RLHF o DPO. La model card indica que la calibracion usada en la cuantizacion (y el entrenamiento de NanoQuant sobre GSM8K) emplea el split de entrenamiento de GSM8K con el formato de las preguntas de test, lo que constituye una advertencia metodologica relevante. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento aritmetico y resolucion de problemas de primaria en teoria, pero degradado de forma severa por la cuantizacion: 0,2 % estricto y 2,1 % flexible en GSM8K.
- Comprension de sentido comun y preguntas de opcion multiple: ARC-easy 43,6 %, ARC-challenge 26,5 %, PIQA 60,3 %.
- Modelado de lenguaje: perplejidad de 14,43 en WikiText-2.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de pensamiento en la informacion disponible.
- El modelo base Qwen3-8B soporta funciones avanzadas, pero la cuantizacion de 1 bit y la falta de verificacion impiden asumir que se preserven.

## Casos de uso

- Reproduccion de experimentos de cuantizacion: el modelo se publica para comprobar el resultado de NanoQuant a 1 bit sobre un modelo afinado en matematicas; se usaria en un banco de pruebas de investigacion, no como modelo de servicio.
- Analisis de degradacion por cuantizacion: sirve como punto de referencia extremo (0,99 bits por peso) para estudiar la caida de rendimiento frente a cuantizaciones de 4 u 8 bits sobre el mismo modelo base.
- Validacion de scripts de carga personalizados: permite probar el flujo `load_nanoquant.py` y las dependencias de `transformers==4.51.3` y el fork de NanoQuant en un entorno controlado.
- Estudio de calibracion con WikiText: dado que la calibracion se hizo con 128 muestras de 2.048 tokens y semilla 0, este artefacto permite comparar variaciones de calibracion y semilla sobre la misma arquitectura.
- Educacion sobre riesgos de cuantizacion agresiva: util como ejemplo documentado de que una compresion a 1 bit destruye capacidades de razonamiento aunque el modelo mantenga una perplejidad aparentemente razonable (14,43 en WikiText-2).
- Auditoria de reproducibilidad: el repositorio incluye la carpeta `logs/` y el enlace al codigo de experimentos, lo que permite a terceros repetir la evaluacion con lm_eval 0.4.13.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluados con lm_eval 0.4.13; GSM8K con 5 ejemplos, ARC y PIQA sin ejemplos, precision normalizada sobre elecciones; perplejidad sobre el split de test de WikiText-2 en ventanas de 2.048 tokens):

| Medida | Valor |
|---|---|
| GSM8K, estricto | 0,2 % |
| GSM8K, flexible | 2,1 % |
| ARC-easy | 43,6 % |
| ARC-challenge | 26,5 % |
| PIQA | 60,3 % |
| Perplejidad WikiText-2 (menor es mejor) | 14,43 |
| Tamano en GB, calculado por recuentos de bits | 3,35 |

No se proporcionan resultados del modelo base sin cuantizar ni de la variante fina sin comprimir, por lo que no es posible cuantificar la caida exacta por la cuantizacion en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en pesos (tamano del repositorio), mas la sobrecarga de embeddings y cabeza en 16 bits y las activaciones; la model card no ofrece una cifra de VRAM total.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs de consumo con al menos 6-8 GB de VRAM disponibles, aunque no hay confirmacion del autor.
- Opciones de despliegue: no es compatible con `AutoModelForCausalLM.from_pretrained`; requiere `load_nanoquant.py`, `transformers==4.51.3`, `safetensors`, `huggingface_hub` y `git+https://github.com/SamsungLabs/NanoQuant@a9e0a43`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | GSM8K | Contexto | Licencia |
|---|---|---|---|---|---|
| eigensmith/Qwen3-8B-GSM8K-finetuned-NanoQuant-1bit-wikitext-calib | 8.000 M (base), 0,99 bits/peso | NanoQuant 1 bit con script propio | 0,2 % estricto / 2,1 % flexible | no disponible | Apache-2.0 |
| eigensmith/Qwen3-8B-GSM8K-finetuned | 8.000 M | safetensors sin cuantizar | no disponible | no disponible | Apache-2.0 (heredada) |
| Qwen3-8B (base) | 8.000 M | safetensors | no disponible en esta ficha | no disponible | Apache-2.0 |
| Alternativas cuantizadas de Qwen3-8B (p. ej. GGUF Q4/Q8) | 8.000 M | GGUF, 4-8 bits | no disponible en esta ficha | no disponible | Apache-2.0 |

No se han publicado en la informacion disponible resultados de benchmarks de los modelos comparables; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo falla en matematicas de primaria y que se publica para comprobar el resultado, no para su uso. No debe desplegarse en produccion.
- Riesgo alto de alucinacion y de respuestas incorrectas en tareas de razonamiento, derivado de la cuantizacion a 0,99 bits por peso.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base Qwen3-8B y del ajuste sobre GSM8K.
- Idiomas: solo ingles etiquetado; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Metodologia: la mayoria de ajustes se ejecutaron con una sola semilla; al repetir con otra semilla, GSM8K vario hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos. Las respuestas por pregunta no se guardaron, por lo que verificar una puntuacion exige repetir la evaluacion.
- La calibracion de GSM8K (y el entrenamiento de NanoQuant sobre el) usa el split de entrenamiento de GSM8K con el formato de las preguntas de test, lo que introduce una fuente de contaminacion metodologica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado funcional del modelo lo desaconseja.
- La carga requiere un script propio y una version fijada de transformers; no funciona con el flujo estandar de `from_pretrained`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-GSM8K-finetuned-NanoQuant-1bit-wikitext-calib
- Modelo base (ajuste fino): https://huggingface.co/eigensmith/Qwen3-8B-GSM8K-finetuned
- NanoQuant (Samsung Labs, Apache-2.0): https://github.com/SamsungLabs/NanoQuant
- Codigo de experimentos (en publicacion, el enlace puede no funcionar aun): https://github.com/eigensmith/bits-vs-brains
- Dataset de evaluacion GSM8K: https://huggingface.co/datasets/openai/gsm8k
