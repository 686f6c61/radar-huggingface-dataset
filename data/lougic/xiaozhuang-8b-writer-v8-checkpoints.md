# lougic/Xiaozhuang-8B-Writer-v8-Checkpoints

## Resumen

Xiaozhuang-8B-Writer-v8-Checkpoints es un archivo de investigacion publicado por el usuario lougic en Hugging Face que reune una serie de checkpoints intermedios de LoRA entrenados para escritura creativa en chino. Los adaptadores se montan sobre el modelo base Qwen3-8B-Base de Alibaba y estan orientados a generacion de ficcion en chino, con inclusion de material para adultos.

Cada directorio del repositorio contiene una LoRA independiente de rango 32 y alpha 64, con 252 pares de matrices en F32 y 87.293.952 coeficientes. El archivo agrupa tres series experimentales (mixedA, mixedB y mixedC) con distintos pasos de actualizacion, lo que permite inspeccionar la evolucion del entrenamiento en torno al checkpoint recomendado A150 de la publicacion principal.

La relevancia actual es acotada: se trata de un modelo de investigacion sin descargas ni validacion externa publicada, con licencia no especificada y alcance limitado al chino. Su interes reside en la trazabilidad de los pasos de entrenamiento y en el uso de DPO combinado con LoRA sobre una base de 8B, no en prestaciones de vanguardia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre Qwen3-8B-Base |
| Parametros totales | 87.293.952 coeficientes por adaptador LoRA (rango 32, alpha 64, 252 pares de matrices F32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen3-8B-Base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible (se indica que el base es Apache-2.0 y que los terminos del adaptador siguen el proyecto original) |
| Formato de pesos | safetensors con configuracion PEFT/LoRA |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 sobre Qwen3-8B-Base, con 252 pares de matrices F32 y 87.293.952 coeficientes. El repositorio incluye tres series experimentales con checkpoints en distintos pasos: mixedA (50, 100, 200, 250 y 300), mixedB (50, 100, 150 y 159) y mixedC (50, 100, 150 y 200). Cada directorio es una LoRA independiente y no deben apilarse adaptadores de distintos pasos.

El entrenamiento combina LoRA con DPO (Direct Preference Optimization), segun las etiquetas del repositorio. La model card menciona un checkpoint recomendado A150 y una primera etapa de SFT, ambos ya presentes en la publicacion principal. Se indica que el A150 mostro una reduccion del 6,3% en errores medios respecto a una linea base "annealed" en 99 prompts de escritura de esquema, aunque estos resultados solo se atribuyen al A150 y no a los checkpoints intermedios de este repositorio. No se detallan volumenes de tokens, composicion del dataset ni hiperparametros adicionales.

## Capacidades

- Generacion de texto en chino, orientada a ficcion y escritura creativa.
- Escritura de novelas y narrativa, con prompts de esquema ("outline prompts") como caso de evaluacion mencionado.
- Checkpoints intermedios para analisis del efecto del numero de pasos de entrenamiento sobre la calidad de escritura.
- Entrenamiento con DPO para ajuste por preferencias.
- Capacidad de material para adultos, marcada con la etiqueta not-for-all-audiences.
- Soporte de tool calling, agentes, razonamiento multi-paso o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento LoRA: comparar checkpoints de una misma serie (por ejemplo, mixedA entre los pasos 50 y 300) para estudiar como evoluciona la calidad de generacion con el numero de pasos.
- Estudio de DPO en escritura creativa: usar los checkpoints como material de analisis para documentar el efecto del ajuste por preferencias en narrativa en chino.
- Generacion de ficcion en chino como uso experimental: cargar un adaptador concreto sobre Qwen3-8B-Base con el modelo de prompts original para tareas de escritura narrativa controlada.
- Reproducibilidad de experimentos: el repositorio incluye un script check.py y un fichero WEIGHTS.sha256 para verificar la integridad de los pesos en CPU antes de su uso.
- Comparacion de series experimentales (A, B y C): evaluar cualitativamente diferencias entre grupos de entrenamiento en las mismas condiciones de base y prompt.
- Base para desarrollos derivados de investigacion: partir de los adaptadores como punto inicial para nuevas rondas de SFT o DPO en el mismo dominio, teniendo en cuenta la licencia no disponible.

## Benchmarks y rendimiento

La unica cifra publicada es que el checkpoint recomendado A150 (de la publicacion principal, no de este archivo) reduce los errores medios un 6,3% respecto a la linea base "annealed" en 99 prompts de escritura de esquema. No se aportan resultados para MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ni comparaciones cuantitativas con modelos alternativos.

| Metrica | Resultado |
|---|---|
| Prompts de escritura de esquema (A150, publicacion principal) | -6,3% de errores medios frente a la linea base annealed (99 prompts) |
| Otros benchmarks estandar | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre Qwen3-8B-Base, la memoria depende del formato y cuantizacion del modelo base, que no se detallan.
- GPU recomendadas: no disponible; no se especifican A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: no disponible por falta de datos de cuantizacion y requisitos.
- Opciones de despliegue: inferencia mediante PEFT (PeftModel sobre AutoModelForCausalLM) y el entorno runtime de la publicacion principal; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos cuantitativos ni de la model card para establecer una comparacion con alternativas de la misma categoria. Como referencia estructural, el adaptador depende de Qwen3-8B-Base y comparte su arquitectura base; no obstante, no se aportan parametros comparativos, benchmarks ni disponibilidad de otros modelos similares.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xiaozhuang-8B-Writer-v8-Checkpoints | 87.293.952 coeff. LoRA (rango 32) | no disponible | no disponible | Hugging Face (0 descargas) |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del adaptador; se indica que el base es Apache-2.0, pero los terminos del adaptador siguen el proyecto original sin detallarse. No se puede asumir uso comercial libre.
- Contenido para adultos: el repo esta marcado como not-for-all-audiences y contiene material maduro; es necesario controlar el acceso y las politicas de uso.
- Idioma: solo chino (zh); no se garantiza calidad en otros idiomas.
- Investigacion en curso: los checkpoints intermedios no estan evaluados y la model card advierte de que no se atribuyen resultados a estos pasos.
- Uso incorrecto de adaptadores: cada carpeta es una LoRA independiente; no deben apilarse adaptadores de distintos pasos.
- Sin datos de contexto, cuantizacion ni requisitos de hardware, lo que dificulta una evaluacion de despliegue en produccion.
- Sin descargas ni validacion externa en el momento de la consulta, por lo que la fiabilidad practica no esta contrastada.
- No se incluyen textos de entrenamiento, conversaciones privadas ni pesos del modelo base en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lougic/Xiaozhuang-8B-Writer-v8-Checkpoints
- Publicacion principal (LoRA recomendada v8): https://huggingface.co/lougic/Xiaozhuang-8B-Writer-LoRA-v8
- Repositorio de experimentos y uso: https://github.com/2485384996-bit/xiaozhuang-kit/tree/main/models/xz8b-v8
- Fichero de hashes SHA-256: https://huggingface.co/lougic/Xiaozhuang-8B-Writer-v8-Checkpoints/blob/main/WEIGHTS.sha256
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Base fijada por revision: https://huggingface.co/Qwen/Qwen3-8B-Base/tree/49e3418fbbbca6ecbdf9608b4d22e5a407081db4
- Licencia del base: https://huggingface.co/lougic/Xiaozhuang-8B-Writer-v8-Checkpoints/blob/main/BASE_LICENSE.txt
