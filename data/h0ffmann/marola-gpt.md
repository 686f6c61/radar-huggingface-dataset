# h0ffmann/marola-gpt

## Resumen

marola-gpt 0.3.0 es un adaptador LoRA publicado por el usuario h0ffmann (marca marola.dev) sobre el checkpoint cuantizado en 4 bits `unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit`, del que hereda una base de 30.000 millones de parametros. Se trata de un proyecto educativo y experimental orientado a la continuacion de texto en portugues sobre notas de tematica oceanica y de seguridad marina, no de un asistente conversacional.

El adaptador anade 7.348.224 parametros entrenables (LoRA con r=8 y alpha=16 sobre las proyecciones `q_proj` y `v_proj`) y fue entrenado durante 200 pasos, con parada temprana en el paso 125, sobre un corpus minimo de 7 notas y 3.436 tokens en bloques de 128. La mejor perdida de validacion registrada es 1,5949 en el paso 50.

Su relevancia es limitada desde el punto de vista tecnico: el volumen de datos y el numero de parametros entrenados son demasiado pequenos para producir un modelo con capacidades generales fiables. Resulta util como ejemplo reproducible de flujo de ajuste fino con PEFT y Unsloth, y como caso de estudio de un pipeline de publicacion de adaptadores con licencia Apache 2.0. El repositorio ocupa 0,0 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Muse Glimmer 1.5 de 30B; r=8, alpha=16, modulos `q_proj` y `v_proj` |
| Parametros totales | 7.348.224 parametros entrenables en el adaptador; modelo base de 30B (no incluido en el repositorio) |
| Parametros activos | No aplica (el modelo base no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el base de referencia esta cuantizado en 4 bits (bnb-4bit) |
| Idiomas soportados | Portugues (`pt`) segun la model card y las etiquetas |
| Licencia | Apache 2.0 (adaptador y base); codigo de entrenamiento MIT |
| Formato de pesos | Safetensors (PEFT/LoRA); el base en formato de Unsloth 4-bit |

## Arquitectura y entrenamiento

El modelo no es una arquitectura nueva, sino un adaptador de bajo rango acoplado a `unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit` en la revision `1ee83f74e681580bb37c6ceb1fc6b08369ca0a0c`. Se aplica LoRA con rango 8 y alpha 16 unicamente a las proyecciones de consulta y valor de la atencion, lo que da lugar a 7.348.224 parametros entrenables. El modelo base permanece sin cambios y se descarga por separado.

El entrenamiento se realizo sobre marola-corpus v0.1.0 (revision `f90a6094f713`), compuesto por 7 notas y 3.436 tokens en bloques de 128, durante 200 pasos con parada temprana en el paso 125 y una mejor perdida de validacion de 1,5949 en el paso 50. El codigo de entrenamiento (`sea/finetune_tucano.py`, en el repositorio marola-dev/marola-ml, revision `06d6e713d151`) es MIT. No se documentan tecnicas de RLHF, DPO u optimizaciones de decodificacion, ni datos sobre composicion detallada del dataset mas alla de su tematica y tamano.

## Capacidades

- Continuacion de texto a partir de una peticion breve, principalmente en portugues.
- Ajuste estilistico sobre notas de tematica oceanica y de seguridad marina.
- Uso educativo como referencia de un flujo de ajuste fino LoRA sobre un modelo de 30B cuantizado en 4 bits.
- No es un asistente: la model card indica explicitamente que no esta disenado para responder como tal.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades de vision, audio, codigo ni matematicas.
- Idiomas: portugues, segun la model card; no se confirma multilingue.

## Casos de uso

- Experimento de continuacion de texto en portugues: partiendo de una frase relacionada con el mar, el adaptador reproduce el estilo de las notas del corpus; adecuado porque el entrenamiento se ha limitado a ese dominio.
- Docencia de ajuste fino con LoRA: sirve para ilustrar como se construye, entrena y publica un adaptador con PEFT y Unsloth sobre un modelo base de 30B en 4 bits, con un coste de entrenamiento extremadamente bajo.
- Reproduccion de experimentos de PEFT: el repositorio y el codigo de entrenamiento permiten repetir el pipeline con marola-corpus y verificar las cifras de perdida.
- Pruebas de integracion de adaptadores: util para validar un entorno CUDA de Muse Glimmer y el comando `just marola-gpt-ask "A água-viva" --version 0.3.0` antes de despliegues mayores.
- Ejemplo de gobernanza de publicacion de modelos: el repositorio muestra el patron de etiquetar el base usado, la revision exacta, la licencia y los creditos.
- Generacion de texto sobre tematica marina en entornos controlados: en escenarios experimentales donde se conozca el contenido y se filtre la salida, por la pequena huella de datos usada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento es la perdida de validacion de 1,5949 en el paso 50 durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el base de 30B en 4 bits requirio una GPU con suficiente memoria para entrenar el adaptador, pero la model card no especifica el modelo de GPU.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no confirmado; el base de 30B en 4 bits excede la configuracion tipica de diagonales de consumo.
- Opciones de despliegue: entorno CUDA de Muse Glimmer definido en marola-ml; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamanos: el repositorio del adaptador ocupa 0,0 GB; los pesos del base se descargan aparte.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA educativos sobre Muse Glimmer 1.5) ni se aportan benchmarks comparativos.

## Limitaciones y advertencias

- El modelo no es un asistente; su salida no debe interpretarse como consejo ni informacion de seguridad sobre el mar, segun advierte la propia model card.
- Corpus de entrenamiento muy pequeno (7 notas, 3.436 tokens), lo que limita severamente la generalizacion y aumenta el riesgo de alucinacion y de sobreajuste al estilo del corpus.
- Riesgo de sesgo derivado de un corpus minimo de origen individual y tematica especifica.
- Limitada al portugues; no se documenta soporte multilingue.
- Longitud de contexto no especificada.
- Requiere descargar el modelo base de 30B en 4 bits por separado; el repositorio del adaptador no es autosuficiente.
- Licencia Apache 2.0 en el adaptador y en el base, compatible con uso comercial, pero el codigo de entrenamiento es MIT y el modelo debe seguir las condiciones del base.
- En produccion, cualquier uso real exigiria evaluacion adicional, validacion de calidad y controles de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/h0ffmann/marola-gpt
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
- Repositorio de codigo: marola-dev/marola-ml en la revision `06d6e713d151` (archivo `sea/finetune_tucano.py`)
- Corpus: marola-corpus v0.1.0 en la revision `f90a6094f713`
