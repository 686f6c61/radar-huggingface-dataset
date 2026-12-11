# Maramdahmen/Gemma-9b-bnb-model-LF

## Resumen

Gemma-9b-bnb-model-LF es un adaptador PEFT (LoRA) publicado por Maram Dahmen sobre el modelo base `unsloth/gemma-2-9b-bnb-4bit`, una version cuantizada a 4 bits de Gemma 2 9B de Google. El adaptador esta especializado en la generacion de codigo para Lingua Franca, un lenguaje de coordinacion para sistemas reactivos de tiempo real. No se trata por tanto de un modelo completo, sino de un conjunto de pesos diferenciales que requieren cargar primero el modelo base cuantizado para poder realizar inferencia.

El modelo hereda la arquitectura transformer decoder-only de Gemma 2 9B, con una ventana de contexto de 8.192 tokens en su configuracion estandar (aunque la model card no la explicita, es la del modelo base). El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA de rango bajo en formato safetensors. La licencia no esta declarada en el repositorio, lo que supone una limitacion relevante para uso comercial.

Su relevancia es acotada: se trata de un ajuste fino experimental, con 7 descargas y 0 likes en el momento de la consulta, orientado a un dominio muy especifico (Lingua Franca) y sin resultados de evaluacion publicados. Resulta util como ejemplo de adaptacion PEFT sobre Gemma 2 con cuantizacion 4-bit, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2 9B) con adaptador LoRA |
| Parametros totales | 9.000 millones (modelo base); el adaptador no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Gemma 2 9B) |
| Tipos de cuantizacion | Base en 4-bit (bnb); adaptador en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); base en formato bnb-4bit |
| Libreria | peft 0.14.0 |
| Modelo base | unsloth/gemma-2-9b-bnb-4bit |
| Tamano del repositorio | 0,3 GB |
| Tarea principal | Generacion de codigo Lingua Franca |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 2 9B, un transformer decoder-only con atencion por ventanas alternas y atencion global, entrenado originalmente por Google. La version base utilizada es la cuantizada a 4 bits publicada por Unsloth, lo que reduce los requisitos de memoria para el ajuste fino. Sobre esa base se ha realizado un ajuste fino con PEFT/LoRA, tecnicamente eficiente en parametros, orientado a la generacion de codigo en Lingua Franca.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, el rango de LoRA, el alpha ni si se aplicaron tecnicas de RLHF o DPO. Tampoco documenta hiperparametros de entrenamiento ni la estrategia de enmascarado de perdida. La innovacion tecnica se limita al uso de LoRA sobre una base cuantizada a 4 bits, una practica habitual para reducir costes de adaptacion.

## Capacidades

- Generacion de codigo en Lingua Franca a partir de instrucciones en lenguaje natural.
- Completado y generacion de fragmentos de codigo en el dominio objetivo.
- Asistencia en tareas de programacion dentro del ecosistema Lingua Franca.
- Razonamiento basico y generacion de texto heredados del modelo base Gemma 2 9B.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de programas Lingua Franca a partir de especificaciones en lenguaje natural: el adaptador traduce descripciones de comportamiento reactivo a codigo LF, aprovechando el ajuste especifico sobre el dominio.
- Asistencia a desarrolladores de sistemas reactivos de tiempo real: sirve como autocompletado de fragmentos LF dentro de un IDE, reduciendo el tiempo de escritura de reactores y temporizadores.
- Prototipado rapido de coordinacion entre componentes: permite generar esqueletos de programas LF que coordinan subsistemas, utiles en fases tempranas de diseno.
- Material didactico y ejemplos: puede emplearse para generar ejemplos de codigo LF en entornos de formacion, siempre con revision humana posterior.
- Pruebas de concepto de adaptacion PEFT sobre Gemma 2: util como referencia tecnica para equipos que quieran replicar el flujo de LoRA sobre bases cuantizadas a 4 bits.
- Generacion de codigo auxiliar en pipelines internos: integrado en scripts de generacion de codigo, puede producir borradores que luego se validan y compilan en el toolchain de Lingua Franca.
- Experimentacion academica sobre ajuste fino en dominios especificos de programacion: sirve como caso de estudio de especializacion de un LLM generalista en un DSL concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion puede realizarse mediante correccion del codigo, tasa de compilacion exitosa, correccion funcional y cumplimiento de requisitos de Lingua Franca, pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit requiere aproximadamente 6-7 GB de VRAM solo para los pesos; con overhead de activaciones y cache KV conviene disponer de 10-12 GB para contextos moderados.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S para despliegue en servidor; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso local comodo.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y en tarjetas de 12 GB con contextos reducidos; en 8 GB es ajustado y requiere cuantizacion adicional del adaptador o contextos muy cortos.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de si se fusiona el adaptador con el base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-9b-bnb-model-LF | 9B (adaptador LoRA) | no disponible | Codigo Lingua Franca | no disponible | Hugging Face (7 descargas) |
| Gemma 2 9B (base) | 9B | 8.192 tokens | Proposito general | Gemma Terms of Use | Hugging Face, ampliamente disponible |
| CodeGemma 7B | 7B | 8.192 tokens | Codigo general | Gemma Terms of Use | Hugging Face |
| CodeLlama 7B | 7B | 16.384 tokens | Codigo general | Llama 2 Community License | Hugging Face, Meta |

La comparativa es orientativa: el adaptador de Maram Dahmen no compite en rendimiento general con los modelos de codigo citados, sino que se limita a un DSL especifico y carece de evaluacion publica. Los datos de contexto y licencia de los modelos comparables provienen de sus respectivas model cards publicas.

## Limitaciones y advertencias

- El codigo generado puede contener errores de sintaxis o de logica; debe compilarse y probarse antes de usarse.
- El rendimiento depende del dataset de entrenamiento, no documentado.
- El modelo esta especializado en Lingua Franca y su rendimiento fuera de ese dominio sera inferior al de Gemma 2 9B sin adaptar.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial; ademas, el modelo base Gemma 2 esta sujeto a los Gemma Terms of Use.
- No hay resultados de benchmarks ni evaluacion formal publicados.
- El adaptador requiere cargar el modelo base cuantizado a 4 bits, con la perdida de precision que ello implica.
- Riesgo de alucinacion de APIs o construcciones inexistentes de Lingua Franca.
- Sesgos: no documentados; hereda los del modelo base Gemma 2.
- Idiomas soportados no declarados; la model card esta en ingles y no se especifica cobertura multilingue.
- Repositorio con muy poca traccion (7 descargas, 0 likes), lo que reduce la confianza en su mantenimiento y validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Maramdahmen/Gemma-9b-bnb-model-LF
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-bnb-4bit
- Gemma 2 (Google): https://huggingface.co/google/gemma-2-9b
- Libreria PEFT: https://huggingface.co/docs/peft
- Lingua Franca: https://www.lf-lang.org/
