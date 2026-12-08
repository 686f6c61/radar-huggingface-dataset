# 16th-research-lab-ai/actum-az-31b

## Resumen

Actum AZ 31B es un modelo multimodal de tipo image-text-to-text desarrollado por 16th Research Lab AI, construido sobre la familia Gemma 4 (etiqueta `gemma4` en el repositorio) y especializado en traduccion y edicion de texto para el par de idiomas azerbaiyano-ruso, con soporte adicional de ingles. Con 31.273.086.512 parametros en formato safetensors, se posiciona en la franja de modelos densos de gran tamano orientados a tareas linguisticas de alta precision en lenguas de bajos recursos.

El modelo resuelve un problema concreto: la escasez de sistemas de traduccion y edicion de texto de calidad para azerbaiyano, una lengua turquica con recursos limitados en comparacion con idiomas mayoritarios. Al partir de una base Gemma 4 y anadir capacidades de vision (image-text-to-text), el modelo puede procesar documentos escaneados, capturas o imagenes con texto para traducirlos o editarlos, lo que amplia su utilidad mas alla del texto plano.

Es relevante ahora porque combina tres factores poco habituales en un mismo artefacto: licencia Apache 2.0 (permisiva para uso comercial), pesos en safetensors y GGUF (despliegue tanto en servidores como en entornos locales), y una especializacion clara en un par linguistico desatendido. El acceso es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (image-text-to-text) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe version GGUF; niveles concretos no especificados) |
| Idiomas soportados | azerbaiyano (az), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se etiqueta como `gemma4`, lo que indica que su arquitectura base es la familia Gemma 4 de Google, un transformer denso con componentes multimodales para procesamiento de imagen y texto. El pipeline declarado es `text-generation` y la tarea `image-text-to-text`, lo que sugiere un encoder visual acoplado a un decoder de lenguaje, siguiendo el patron de los modelos Gemma multimodales. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni configuracion del encoder de vision en la informacion proporcionada.

Tampoco se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado especifico para traduccion y edicion. Las etiquetas del repositorio (`translation`, `text-editing`, `conversational`) indican que el ajuste se orienta a tareas de traduccion az-ru, edicion de texto y conversacion, pero no se detalla la metodologia. Cualquier afirmacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional en azerbaiyano, ruso e ingles.
- Traduccion bidireccional entre azerbaiyano y ruso, con el ingles como idioma puente o adicional.
- Edicion de texto: reescritura, correccion y transformacion de pasajes.
- Procesamiento de imagen y texto (image-text-to-text): lectura de contenido visual con texto para traduccion o edicion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Capacidades de audio: no disponibles.
- Capacidades matematicas y de codigo: no documentadas especificamente; al derivar de Gemma 4 podrian estar presentes, pero no se confirma en la informacion.

## Casos de uso

- Traduccion de documentacion tecnica az-ru: el modelo puede traducir manuales, contratos o guias entre azerbaiyano y ruso manteniendo terminologia consistente, gracias a su ajuste especifico en ese par linguistico.
- Localizacion de interfaces y contenidos digitales: traduccion de cadenas de UI, textos de marketing y contenidos web del azerbaiyano al ruso (o viceversa) para mercados de la region caucasica y rusofona.
- Digitalizacion de documentos escaneados: al ser image-text-to-text, puede procesar imagenes de formularios, carteles o PDFs escaneados y extraer o traducir el texto contenido.
- Edicion y correccion de textos en azerbaiyano: reescritura de borradores, correccion de estilo y normalizacion ortografica en una lengua con pocas herramientas de calidad disponibles.
- Atencion al cliente bilingue az-ru: gestion de conversaciones multi-turno en ambos idiomas para empresas que operan en Azerbaiyan y comunidades rusoparlantes.
- Investigacion linguistica y creacion de corpus: generacion de pares de traduccion y textos editados para construir datasets en azerbaiyano, un idioma con recursos limitados.
- Asistencia a traductores profesionales: borradores de traduccion y edicion asistida que el traductor humano revisa, aprovechando la licencia Apache 2.0 para integrarlo en herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 62-63 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 31-32 GB, viable en una A100 40 GB o H100.
- VRAM estimada en cuantizacion de 4 bits (si la version GGUF lo permite): aproximadamente 16-18 GB, lo que lo situa en el limite de GPUs de consumo como la RTX 4090 (24 GB) o la RTX 3090 (24 GB).
- GPU recomendadas: H100 80 GB o A100 80 GB para FP16; A100 40 GB o L40S para 8 bits; RTX 4090/3090 para cuantizaciones de 4 bits.
- Despliegue: compatible con transformers (libreria declarada); la presencia de GGUF sugiere soporte para llama.cpp y potencialmente Ollama; para servidores, vLLM o TGI son opciones habituales aunque no se confirman explicitamente en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Actum AZ 31B | 31,27 B | no disponible | az, ru, en | Apache 2.0 | safetensors, GGUF |
| Gemma 4 (base) | no disponible | no disponible | multilingue | Gemma license | safetensors |
| Modelos de traduccion az-ru especializados | tipicamente < 1 B a 7 B | variable | az, ru | variable | variable |

La comparativa con alternativas directas es limitada: no existen muchos modelos de 31 B especializados en azerbaiyano. Frente a la base Gemma 4, Actum AZ 31B anade el ajuste especifico az-ru y la orientacion a edicion de texto, a costa de un alcance linguistico mas reducido. Frente a modelos de traduccion dedicados de menor tamano, ofrece mayor capacidad de contexto conversacional y vision, pero con requisitos de hardware mucho mayores. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar despliegues automatizados.
- Alcance linguistico limitado: solo az, ru y en; el rendimiento fuera de estos idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido en traducciones o ediciones, especialmente en terminologia tecnica o textos largos.
- Sesgos: no se ha publicado informacion sobre sesgos de genero, politicos o culturales; en un par linguistico con contexto geopolitico sensible (azerbaiyano-ruso) conviene auditar las salidas.
- Longitud de contexto desconocida: no se puede garantizar el procesamiento de documentos largos sin pruebas previas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas; la validacion corre a cargo del usuario.
- Licencia Apache 2.0: permisiva para uso comercial, pero el acceso gated puede imponer terminos adicionales que deben revisarse antes de produccion.
- Repositorio de 175,3 GB: requiere almacenamiento considerable y planificacion de descarga; las cuantizaciones GGUF reducen el peso pero no se detallan los niveles disponibles.
- Fecha de creacion en 2026 y cero descargas: modelo muy reciente y sin validacion comunitaria, lo que aumenta el riesgo en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/16th-research-lab-ai/actum-az-31b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
