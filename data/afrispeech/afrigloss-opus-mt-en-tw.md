# AfriSpeech/afrigloss-opus-mt-en-tw

## Resumen

AfriSpeech/afrigloss-opus-mt-en-tw es un modelo de traduccion automatica especializado en el par ingles → twi (akan), desarrollado por AfriSpeech dentro del marco Afri-Gloss-MT. Su particularidad es que permite imponer terminologia concreta en la traduccion: el usuario inserta el termino objetivo entre parentesis angulares en la frase de origen y el modelo lo respeta en la salida, lo que resuelve el problema del control terminologico en traduccion especializada (dominios juridicos, medicos, tecnicos o religiosos) sin necesidad de reentrenar el sistema.

Tecnicamente es un modelo MarianMT (arquitectura transformer encoder-decoder de traduccion, originalmente de la familia OPUS-MT de Helsinki-NLP) afinado sobre corpus paralelos multiversion de AfriSpeech, con sustituciones verificadas de sintagmas nominales. Con 73,38 millones de parametros y un repositorio de 0,6 GB, esta disenado para inferencia ligera tanto en CPU como en GPU.

Es relevante ahora porque las lenguas africanas de bajos recursos siguen infrarrepresentadas en los sistemas de traduccion comerciales, y la capacidad de forzar glosarios en linea ofrece una via practica para desplegar traduccion consistente en contextos institucionales sin costes de personalizacion por cliente. Su licencia CC-BY-NC 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, familia OPUS-MT) |
| Parametros totales | 73.380.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa max_length=128 en generacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles), twi (akan) |
| Licencia | CC-BY-NC 4.0 (Attribution-NonCommercial) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Pipeline | translation |
| Dataset de entrenamiento | AfriSpeech/gloss-mt-train-en, subconjunto "tw" |

## Arquitectura y entrenamiento

El modelo se basa en MarianMT, una arquitectura transformer encoder-decoder optimizada para traduccion automatica neuronal, originalmente desarrollada en el proyecto OPUS-MT. Con 73,38 millones de parametros, se situa en el rango de los modelos de traduccion compactos, lo que explica su velocidad de inferencia y su viabilidad en CPU.

El afinamiento se realizo sobre el subconjunto twi del dataset AfriSpeech/gloss-mt-train-en, construido a partir de corpus paralelos multiversion de AfriSpeech/africa-corpus y AfriSpeech/african-corpus-jw. La model card indica que el entrenamiento se hizo "hasta convergencia sobre bitexto completo" con sustituciones de sintagmas nominales verificadas al 100 % en su posicion original. La innovacion principal es el mecanismo de glosario en linea: durante el entrenamiento se inyectan terminos objetivo entre parentesis angulares en la frase fuente, de modo que el modelo aprende a copiarlos en la traduccion de forma fluida (control terminologico zero-shot). No se documentan fases de RLHF ni DPO, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Traduccion automatica ingles → twi (akan) de texto general.
- Control terminologico zero-shot: acepta terminos objetivo inyectados entre parentesis angulares en la frase fuente y los preserva en la salida.
- Integracion con glosarios o diccionarios externos para forzar terminologia consistente.
- Traduccion de frases con sustituciones de sintagmas nominales en su posicion original.
- Inferencia ligera en CPU y GPU gracias a su tamano reducido.
- Decodificacion por busqueda en haz (beam search), con num_beams configurable.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion institucional con terminologia controlada: en administraciones publicas o ONG que traducen materiales al twi, se puede inyectar el vocabulario oficial aprobado entre parentesis angulares para garantizar consistencia terminologica entre documentos.
- Localizacion de contenido religioso o cultural: el ejemplo de la model card (frase con terminos como kannifoɔ, apam y bepɔ) muestra su utilidad para traducir textos donde ciertos terminos tienen una traduccion fijada por la comunidad.
- Traduccion de documentacion medica o juridica: permite fijar terminos tecnicos sensibles para evitar variaciones que comprometan la comprension, usando el glosario del organismo correspondiente.
- Integracion en pipelines de traduccion asistida por ordenador (CAT): el modelo puede actuar como motor de pre-traduccion en herramientas como OmegaT o Trados, con el glosario del cliente inyectado automaticamente.
- Despliegue en entornos con recursos limitados: al ser un modelo de 73 millones de parametros, puede ejecutarse en servidores sin GPU o en dispositivos modestos, lo que facilita su uso en regiones con infraestructura limitada.
- Investigacion en traduccion de lenguas de bajos recursos: sirve como linea base reproducible para experimentos de control terminologico en akan y otras lenguas africanas dentro del marco Afri-Gloss-MT.
- Generacion de subtitulos o traduccion de contenido audiovisual: su velocidad de inferencia permite procesar lotes grandes de segmentos cortos con terminologia fija por serie o proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (modelo de 73,38 millones de parametros, ~0,3 GB de pesos en fp32), por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en RTX 3060, RTX 4090, T4, A100 o H100, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- CPU: viable para inferencia en produccion gracias al tamano reducido del modelo y a la arquitectura MarianMT.
- Opciones de despliegue: transformers (MarianMTModel y MarianTokenizer), servidores de inferencia compatibles con modelos de traduccion; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo destaca "inferencia de alto rendimiento" por estar construido sobre MarianMT.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Control de glosario |
|---|---|---|---|---|---|
| AfriSpeech/afrigloss-opus-mt-en-tw | 73,38 M | en → twi | no disponible | CC-BY-NC 4.0 | Si (terminos entre parentesis angulares) |
| Helsinki-NLP/opus-mt-en-tw (familia OPUS-MT) | rango similar (no verificado en la informacion disponible) | en → twi | no disponible | habitualmente CC-BY 4.0 (no verificado) | No documentado |
| NLLB-200 (Meta) | 600 M a 54 B segun variante | 200 lenguas, incluido twi | no disponible | CC-BY-NC 4.0 | No |

La comparativa con OPUS-MT y NLLB se ofrece como referencia de categoria; los datos de esos modelos no proceden de la informacion proporcionada y deben verificarse en sus fichas oficiales. La ventaja diferencial de este modelo frente a alternativas genericas es el control terminologico explicito, no la cobertura linguistica ni el rendimiento bruto.

## Limitaciones y advertencias

- Licencia CC-BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Modelo de un solo par de idiomas (en → twi); no soporta traduccion inversa ni otras lenguas.
- El control de glosario depende de que los terminos se inserten correctamente entre parentesis angulares; un formateo incorrecto puede degradar la traduccion.
- Riesgo de alucinacion y de omision de terminos en frases largas o con estructuras sintacticas complejas; no se documentan tasas de error.
- El twi es una lengua de bajos recursos: la cobertura del corpus de entrenamiento puede ser limitada y sesgada hacia ciertos dominios (el ejemplo de la model card es de caracter religioso).
- No se documentan evaluaciones de sesgo, robustez ni calidad por dominio.
- Longitud de contexto no especificada; el ejemplo de inferencia limita la generacion a 128 tokens, lo que sugiere un uso orientado a frases u oraciones, no a documentos largos.
- Sin datos publicados de benchmarks: la calidad real frente a alternativas no puede verificarse a partir de la informacion disponible.
- El modelo se creo en octubre de 2026 y cuenta con muy pocas descargas (18) y ningun "like", por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfriSpeech/afrigloss-opus-mt-en-tw
- Coleccion Afri-Gloss-MT Models: https://huggingface.co/collections/AfriSpeech/afri-gloss-mt-models-6adce3a3c13c6a86f07b6e6d
- Dataset de entrenamiento: https://huggingface.co/datasets/AfriSpeech/gloss-mt-train-en
- Licencia CC-BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Articulo de referencia (cita de la model card): Owusu, Mich-Seth, "Afri-Gloss-MT: In-Place Glossary Constraints for African Machine Translation", arXiv preprint, 2026 (sin enlace directo disponible)
