# mradermacher/Wroblex-1.7B-v0.1-GGUF

## Resumen

Wroblex-1.7B-v0.1-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Wroblex-1.7B-v0.1, desarrollado originalmente por SlayerLab y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 1.728.801.600 parametros orientado a conversacion, con especial enfasis en el idioma polaco y en el ambito legal, segun las etiquetas de la model card (polish, legal, sft). La arquitectura aparece etiquetada como liquid y lfm3, lo que apunta a un modelo de la familia Liquid Foundation Models, aunque la model card no detalla la arquitectura interna.

El modelo esta entrenado mediante SFT (supervised fine-tuning) y soporta los idiomas polaco e ingles. Su relevancia practica radica en que permite ejecutar un modelo conversacional especializado en polaco y dominio legal en hardware de consumo gracias a las cuantizaciones GGUF, que van desde 0,9 GB (Q2_K) hasta 3,6 GB (f16). La licencia es lfm1.0 (etiquetada como "other" en el Hub), lo que condiciona su uso comercial.

Esta ficha se centra en la version cuantizada GGUF; los datos de arquitectura, entrenamiento y contexto del modelo base SlayerLab/Wroblex-1.7B-v0.1 no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etiquetada como liquid / lfm3; detalles no disponibles |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como liquid y lfm3, lo que sugiere que deriva de la familia Liquid Foundation Models (LFM) de Liquid AI, aunque no se proporcionan detalles sobre el tipo de capas, mecanismo de atencion ni dimensiones internas. El modelo tiene 1.728.801.600 parametros y esta marcado con custom_code, lo que implica que requiere codigo personalizado para cargarse en transformers.

El entrenamiento incluye una fase de SFT (supervised fine-tuning) segun las etiquetas de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal, mas alla de la propia etiqueta liquid.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Especializacion declarada en el ambito legal (etiqueta legal), aunque no se detallan las tareas concretas.
- Ajuste mediante SFT para seguir instrucciones en formato conversacional.
- Capacidad multilingue limitada a polaco e ingles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Asistencia legal en polaco: el modelo esta etiquetado como legal y entrenado en polaco, por lo que puede emplearse para redactar borradores de documentos legales o responder consultas en ese dominio, siempre con revision humana.
- Atencion al cliente en polaco: al ser un modelo conversacional de 1,7B, puede desplegarse en local para gestionar conversaciones multi-turno en polaco con baja latencia en hardware modesto.
- Traduccion polaco-ingles: al soportar ambos idiomas, puede usarse para traduccion asistida de textos generales o legales entre polaco e ingles.
- Prototipado en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (1,2 GB) permiten ejecutar el modelo en portatiles o equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Clasificacion y resumen de documentos legales en polaco: puede procesar textos legales para generar resumenes o extraer informacion, integrado en pipelines de procesamiento documental.
- Investigacion en modelos Liquid: al ser un modelo de la familia lfm3 con codigo personalizado, sirve como referencia para estudiar el comportamiento de esta arquitectura en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB con Q2_K, 1,2 GB con Q4_K_S/Q4_K_M, 1,9 GB con Q8_0 y 3,6 GB con f16, mas el overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para las cuantizaciones Q4 y superiores; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo base usa transformers con custom_code.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~1,7B parametros con soporte para polaco e ingles y licencia lfm1.0; no se pueden establecer comparaciones cuantitativas con alternativas sin datos de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al estar entrenado principalmente en polaco e ingles puede mostrar sesgos linguisticos y culturales propios de esos datos.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,7B; especialmente relevante en el dominio legal, donde las respuestas deben verificarse.
- Limitaciones de contexto o idioma: solo se declaran polaco e ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia: la licencia lfm1.0 (etiquetada como "other") puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en produccion.
- Caveats para produccion: el modelo requiere custom_code en transformers; las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion; las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wroblex-1.7B-v0.1-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wroblex-1.7B-v0.1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Wroblex-1.7B-v0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
