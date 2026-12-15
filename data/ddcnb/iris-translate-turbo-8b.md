# ddcnb/Iris-Translate-Turbo-8B

## Resumen

Iris-Translate-Turbo-8B es un modelo de traduccion automatica neuronal desarrollado por el usuario ddcnb, afinado a partir de google/gemma-4-E4B-it. Esta especializado en pares de traduccion que involucran el kazajo (kk), el ruso (ru) y el ingles (en), y se distribuye con la pipeline `translation` de Hugging Face. El modelo emplea la arquitectura Gemma 4 en su variante E4B, con pesos en formato safetensors y una licencia personalizada denominada `iris-translate-turbo-8b`.

El modelo aborda la escasez de sistemas de traduccion de calidad para el kazajo, una lengua de bajos recursos computacionales. Su relevancia radica en que combina un modelo base multimodal (etiquetado como image-text-to-text) con un proceso de destilacion y ajuste fino sobre corpus especificos como KazParC y FineTranslations, ofreciendo metricas declaradas de chrF++, BLEU y COMET sobre FLORES+ devtest.

El acceso al modelo esta restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de la descarga. El repositorio ocupa 15.9 GB y el recuento de parametros no esta verificado, por lo que no debe inferirse el tamano real de los pesos a partir del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B) |
| Parametros totales | No disponible (recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | kk (kazajo), ru (ruso), en (ingles) |
| Licencia | iris-translate-turbo-8b (licencia personalizada, etiquetada como `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E4B-it, un modelo de la familia Gemma 4 en su variante E4B, etiquetado en Hugging Face como `image-text-to-text`, lo que indica que el modelo base tiene capacidad multimodal de entrada imagen-texto. Sobre esta base se ha realizado un ajuste fino orientado a traduccion automatica, con soporte para los pares kk-en, kk-ru, en-kk y ru-kk.

Los datos de entrenamiento declarados en las etiquetas del repositorio incluyen los conjuntos `issai/kazparc`, `HuggingFaceFW/finetranslations`, `HuggingFaceFW/fineweb-2` y `HuggingFaceFW/fineweb-edu`. La etiqueta `distillation` sugiere que el proceso de ajuste incorpora destilacion de conocimiento, aunque no se detalla el profesor utilizado ni el numero de tokens de entrenamiento. No se dispone de informacion sobre el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica entre kazajo (kk), ruso (ru) e ingles (en) en ambos sentidos.
- Generacion de texto en los tres idiomas soportados.
- Capacidad multimodal heredada del modelo base (entrada image-text-to-text), aunque el ajuste se orienta a traduccion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades de audio.
- Capacidades multilingues limitadas a kk, ru y en.

## Casos de uso

- Traduccion de documentacion tecnica al kazajo: el modelo puede traducir manuales y guias de en o ru a kk, aprovechando su ajuste sobre corpus como FineTranslations para mantener terminologia consistente.
- Localizacion de interfaces de usuario: integrado en pipelines de CI/CD, permite traducir cadenas de texto de aplicaciones entre ru, en y kk de forma automatizada antes del despliegue.
- Atencion al cliente en kazajo: el modelo puede traducir consultas de usuarios kazajos a ruso o ingles para que un sistema posterior las procese, y devolver la respuesta traducida de vuelta al kazajo.
- Traduccion de contenido periodistico y editorial: util para medios que publican en kazajo y ruso y necesitan versiones cruzadas de articulos con calidad verificada mediante COMET.
- Procesamiento de corpus academicos: investigadores que trabajan con textos en kazajo pueden usar el modelo para alinear y traducir documentos de investigacion a ingles para su analisis.
- Generacion de subtitulos y transcripciones multilingues: el modelo puede traducir transcripciones entre los tres idiomas soportados en flujos de postproduccion.
- Traduccion de documentacion legal o administrativa entre ruso y kazajo, un par de especial relevancia en Kazajistan, donde ambos idiomas coexisten oficialmente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FLORES+ devtest (metricas no verificadas):

| Tarea | chrF++ | BLEU | COMET |
|---|---|---|---|
| Traduccion en→kk | 54.92 | 24.32 | 0.9107 |
| Traduccion kk→en | 59.23 | 34.48 | 0.8796 |
| Traduccion ru→kk | 49.36 | 18.32 | 0.8996 |
| Traduccion kk→ru | No disponible en la informacion proporcionada | No disponible | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y el nombre del modelo (8B) no debe usarse para inferir el tamano real de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo es compatible con `transformers` y con endpoints de Hugging Face (`endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa con modelos alternativos de traduccion kk-ru-en. No disponible.

## Limitaciones y advertencias

- El acceso al modelo esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga.
- La licencia es personalizada (`iris-translate-turbo-8b`, etiquetada como `other`); deben revisarse los terminos exactos antes de cualquier uso comercial.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El recuento de parametros no esta verificado; no debe asumirse que el modelo tiene 8B parametros pese al nombre.
- El modelo solo cubre kk, ru y en; no se documenta soporte para otras lenguas.
- No se documenta longitud de contexto, por lo que no puede garantizarse el rendimiento en documentos largos.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos, pero al tratarse de un ajuste fino sobre corpus web (FineWeb, FineWeb-Edu) puede heredar sesgos de dichos datos.
- La capacidad multimodal del modelo base no esta documentada como funcionalidad mantenida tras el ajuste a traduccion.
- El modelo tiene muy pocas descargas (3) y ningun like, lo que indica una validacion comunitaria practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/ddcnb/Iris-Translate-Turbo-8B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset KazParC: https://huggingface.co/datasets/issai/kazparc
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
