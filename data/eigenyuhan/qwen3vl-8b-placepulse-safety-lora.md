# Eigenyuhan/qwen3vl-8b-placepulse-safety-lora

## Resumen

Eigenyuhan/qwen3vl-8b-placepulse-safety-lora es un conjunto de adaptadores LoRA (tres semillas: `final_s1`, `final_s2`, `final_s3`) que especializan el modelo vision-language Qwen3-VL-8B-Instruct de Alibaba Qwen para una tarea concreta: decidir, dados dos pares de imagenes de vista a pie de calle, cual de las dos parece mas segura en terminos de percepcion visual. El modelo base es un transformer multimodal de 8 mil millones de parametros con contexto largo, y los adaptadores se entrenaron sobre el dataset Place Pulse 2.0.

El problema que resuelve es acotado pero relevante para investigacion urbana y analisis de percepcion: convertir un modelo generalista en un clasificador pairwise calibrado para comparaciones A/B de seguridad percibida, con una mejora medible frente al modelo base (65,6 % de precision frente a 63,0 %, y una consistencia de intercambio del 94,3 % frente al 82,4 %). La relevancia actual radica en que demuestra un flujo de trabajo reproducible de fine-tuning LoRA sobre un VLM de 8B para una tarea de percepcion urbana, con codigo y comandos de reproduccion publicados.

El repositorio es pequeno (0,6 GB), contiene solo los pesos de los adaptadores y no los del modelo base, y se distribuye bajo licencia Apache 2.0. No hay pipeline declarado ni idiomas listados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-VL-8B-Instruct; transformer vision-language |
| Parametros totales | 8B en el modelo base; los adaptadores LoRA anaden un subconjunto no cuantificado en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3-VL) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagen y texto. Sobre el se aplican adaptadores LoRA con rango r=16, alpha=32 y dropout 0,05, entrenados tanto en el modelo de lenguaje como en el codificador visual. El entrenamiento se realizo con LlamaFactory, con learning rate 5e-5, scheduler coseno y 2 epocas sobre 10.292 comparaciones de entrenamiento extraidas de 9 ciudades norteamericanas, incluyendo ambas ordenaciones de cada par de imagenes.

La innovacion metodologica principal es el esquema de puntuacion: se aplica softmax sobre los logits del siguiente token para las respuestas "A" y "B", con una instruccion base fija, lo que convierte la eleccion pairwise en una distribucion de probabilidad calibrada. El conjunto de test consta de 5.603 comparaciones de 4 ciudades no vistas durante el entrenamiento. Se publican tres semillas para evaluar la varianza del fine-tuning.

## Capacidades

- Comparacion pairwise A/B de imagenes de vista a pie de calle segun seguridad percibida.
- Puntuacion probabilistica mediante softmax sobre los logits de "A" y "B".
- Consistencia de intercambio alta (94,3 %), es decir, el modelo tiende a mantener la preferencia al invertir el orden de las imagenes.
- Razonamiento visual heredado del modelo base Qwen3-VL-8B-Instruct (descripcion de escenas, comprension de imagenes).
- Capacidades de texto y codigo del modelo base, potencialmente preservadas al ser un adaptador LoRA.
- Soporte multilingue: no disponible en la informacion proporcionada para este adaptador.
- Tool calling y comportamiento agentico: no evaluado en la model card; depende del modelo base.

## Casos de uso

- Investigacion en percepcion urbana: comparar pares de imagenes de Google Street View para estudiar como varian las percepciones de seguridad entre barrios y ciudades, usando la salida probabilistica como variable dependiente.
- Auditoria de infraestructura urbana: priorizar tramos de calle con baja seguridad percibida para intervenciones de iluminacion, vegetacion o mantenimiento, a partir de rankings pairwise generados a escala.
- Validacion de modelos de percepcion: usar las tres semillas publicadas para estimar la varianza del fine-tuning y comparar contra el baseline del modelo base en estudios de robustez.
- Analisis de sesgo geografico: evaluar si el adaptador generaliza a ciudades no incluidas en el entrenamiento (el test usa 4 ciudades reservadas) y detectar diferencias de comportamiento entre regiones.
- Reproduccion de experimentos: servir como referencia reproducible de fine-tuning LoRA sobre un VLM de 8B, con codigo, preparacion de datos y comandos exactos en el repositorio de GitHub asociado.
- Prototipado de herramientas de planificacion urbana: integrar el adaptador en un pipeline que puntue pares de imagenes y genere mapas de calor de seguridad percibida para presentaciones a stakeholders.
- Docencia y formacion: ejemplo practico de adaptacion PEFT de un modelo multimodal para una tarea de clasificacion pairwise con etiquetas crowdsourced.

## Benchmarks y rendimiento

| Metrica | Adaptador LoRA (media de 3 semillas) | Baseline Qwen3-VL-8B-Instruct |
|---|---|---|
| Precision en test (5.603 comparaciones, 4 ciudades reservadas) | 65,6 % +/- 0,4 | 63,0 % |
| Consistencia de intercambio (swap consistency) | 94,3 % | 82,4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene solo los adaptadores LoRA (0,6 GB); para inferencia se necesita ademas el modelo base Qwen3-VL-8B-Instruct.
- VRAM estimada para el modelo base en precision completa (BF16): aproximadamente 16 GB solo para pesos, mas overhead de activaciones y del codificador visual; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de VRAM; a 4 bits: alrededor de 5-6 GB, lo que permite ejecucion en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080.
- GPUs recomendadas para produccion: A100 40/80 GB, H100, L40S; para experimentacion, RTX 4090 o A6000.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; para servirlo se puede fusionar con el modelo base y usar vLLM o TGI, o cargarlo dinamicamente con transformers + peft. Para entornos de consumo, llama.cpp u Ollama requieren conversion previa del adaptador a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eigenyuhan/qwen3vl-8b-placepulse-safety-lora | 8B (base) + LoRA | no disponible | Seguridad percibida pairwise | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | Vision-language general | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de percepcion urbana | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas comparables especificas para la tarea de seguridad percibida pairwise en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas reflejan percepciones crowdsourced de seguridad visual, no resultados objetivos de criminalidad ni de lesiones; no deben usarse como sustituto de datos oficiales.
- El entrenamiento cubre 9 ciudades norteamericanas y el test 4 ciudades reservadas; la generalizacion a otras regiones, paises o tipos de via no esta validada.
- La precision absoluta es moderada (65,6 %), solo 2,6 puntos por encima del baseline; en produccion puede no ser suficiente para decisiones automatizadas sin supervision humana.
- No hay datos publicados sobre sesgos demograficos, socioeconomicos o geograficos del adaptador.
- Riesgo de alucinacion heredado del modelo base en tareas generativas; el adaptador esta disenado para puntuacion pairwise, no para generar descripciones fiables.
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base y de las fuentes de imagenes utilizadas (Google Street View y Place Pulse 2.0 tienen sus propias restricciones de uso).
- El repositorio no declara pipeline, idiomas ni cuantizaciones; conviene verificar la compatibilidad con la version concreta de transformers y peft antes de desplegar.
- Las tres semillas publicadas permiten estimar varianza, pero la desviacion de 0,4 puntos sugiere que diferencias pequenas entre configuraciones pueden no ser significativas.

## Enlaces

- Hugging Face: https://huggingface.co/Eigenyuhan/qwen3vl-8b-placepulse-safety-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de codigo y reproduccion: https://github.com/Sealxuyh/qwen3vl-placepulse-safety
