# mirost/ecql-qwen3-4b-lora-r16

## Resumen

El modelo `mirost/ecql-qwen3-4b-lora-r16` es un adaptador LoRA (PEFT) de rango 16 entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, orientado a la traduccion de lenguaje natural en ruso a ECQL (un lenguaje especifico de dominio tipo DSL). Lo publica el usuario mirost como material educativo y no incluye los pesos del modelo base, solo el adaptador (0,1 GB en safetensors).

El entrenamiento se realizo con QLoRA de 4 bits (NF4) sobre un conjunto muy reducido: 144 ejemplos de entrenamiento y 16 de validacion, durante 3 epocas, con alpha 32, dropout 0,05 y adaptadores en las proyecciones de atencion q_proj, k_proj, v_proj y o_proj. Se ejecuto en una RTX 4070 Laptop GPU.

Su relevancia es limitada: se trata de una prueba de concepto educativa que demuestra el flujo de trabajo de ajuste fino con PEFT, pero el propio autor advierte de que no generaliza a peticiones naturales y no debe usarse en produccion ni para ejecucion autonoma. La evaluacion muestra un 100 % de exact match en el conjunto de test en distribucion (40/40) y un 0 % en un conjunto de desafio formulado de forma independiente (0/20), lo que evidencia sobreajuste a las plantillas sinteticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32; el modelo base tiene 4.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507, no especificada en la ficha) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El ajuste fino emplea LoRA de rango 16 con alpha 32 y dropout 0,05, unicamente en las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento se realizo con QLoRA de 4 bits en formato NF4, lo que permite ejecutar el ajuste en una GPU de consumo como la RTX 4070 Laptop.

No se detalla el numero de tokens de entrenamiento ni la composicion del dataset mas alla de que los conjuntos de entrenamiento y test son sinteticos y basados en plantillas. No se indica el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El repositorio contiene unicamente el adaptador (0,1 GB) y no incluye los pesos del modelo base.

## Capacidades

- Generacion de texto orientada a traduccion de lenguaje natural en ruso a ECQL (DSL de dominio especifico).
- Generacion de consultas ECQL a partir de peticiones en plantilla sobre el dominio de entrenamiento.
- Capacidades conversacionales heredadas del modelo base Qwen3-4B-Instruct-2507.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento o thinking.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Multilingue limitado: el adaptador esta entrenado exclusivamente para ruso.

## Casos de uso

- Prototipado educativo de PEFT: sirve como ejemplo reproducible de un flujo QLoRA completo (preparacion de datos, configuracion LoRA, evaluacion) para quienes aprenden a ajustar modelos con Hugging Face PEFT.
- Generacion de consultas ECQL en entornos controlados: puede transformar peticiones que sigan las plantillas del conjunto de entrenamiento en consultas ECQL validas, util como base para un asistente de consultas en un dominio acotado.
- Evaluacion de sobreajuste: el contraste entre el 100 % en distribucion y el 0 % en el conjunto de desafio lo convierte en un caso de estudio para medir la generalizacion de adaptadores LoRA con datasets minimos.
- Base para ampliar el dataset: el adaptador puede servir de punto de partida para iterar con mas datos y plantillas mas variadas antes de pasar a un ajuste completo.
- Investigacion sobre text-to-DSL: util para comparar estrategias de ajuste (rango, alpha, proyecciones objetivo) en tareas de traduccion a lenguajes especificos de dominio.
- Integracion en pipelines de investigacion con validacion previa: puede emplearse para generar candidatos de consulta que despues se validan sintacticamente antes de cualquier ejecucion, nunca de forma autonoma.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Test en distribucion | Exact match | 40/40 (100 %) |
| Conjunto de desafio independiente | Exact match | 0/20 (0 %) |
| Conjunto de desafio independiente | Validez sintactica | 0 % |

Los conjuntos de entrenamiento y test originales son sinteticos y basados en plantillas. No se han publicado comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 4.000 millones de parametros, la huella depende de la cuantizacion elegida para el modelo base (no documentada).
- GPU recomendadas: no especificadas. El entrenamiento se realizo en una RTX 4070 Laptop GPU con QLoRA 4-bit.
- GPU de consumo: el entrenamiento cabe en una RTX 4070 Laptop; la inferencia depende del modelo base cargado.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 junto con el adaptador mediante la libreria `peft`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mirost/ecql-qwen3-4b-lora-r16 | Adaptador LoRA r=16 sobre base de 4B | No disponible | 100 % en distribucion, 0 % en desafio | No disponible | Hugging Face (adaptador) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Otros adaptadores text-to-DSL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria dentro de la documentacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste severo: 100 % de exact match en distribucion frente a 0 % en un conjunto de desafio formulado de forma independiente.
- El autor advierte explicitamente de que el adaptador no generaliza de forma fiable a peticiones naturales.
- No apto para produccion ni para ejecucion autonoma; las consultas generadas deben validarse antes de usarse.
- Datos de entrenamiento sinteticos y basados en plantillas, con solo 144 ejemplos de entrenamiento y 16 de validacion.
- Limitado al idioma ruso; no se documenta soporte multilingue en el adaptador.
- Licencia no disponible: no se pueden confirmar las condiciones de uso comercial.
- El repositorio no incluye el modelo base, por lo que su uso requiere descargarlo aparte.
- Riesgo de alucinacion y de generar consultas ECQL sintacticamente invalidas fuera del dominio de entrenamiento.
- No se documentan sesgos conocidos ni restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/mirost/ecql-qwen3-4b-lora-r16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Proyecto GitHub: el autor indica que se anadira la URL real tras la publicacion; no disponible en la informacion proporcionada.
