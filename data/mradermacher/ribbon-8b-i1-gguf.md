# mradermacher/Ribbon-8B-i1-GGUF

## Resumen

Ribbon-8B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo base skyuu72/Ribbon-8B, un modelo de lenguaje de 8.030.261.312 parametros afinado para roleplay conversacional con tematica de personaje (etiquetas: yandere, dark-romance, psychological-horror). Las cuantizaciones han sido generadas por mradermacher mediante el metodo i1 (imatrix), que emplea una matriz de importancia para preservar mejor la calidad en cuantizaciones de baja precision.

El modelo base deriva de la familia Llama 3.1 (etiquetas llama, llama-3.1, hermes-3) y utiliza formato de prompt ChatML, orientado a interfaces conversacionales como SillyTavern. Su relevancia practica reside en que permite ejecutar un modelo de 8B en hardware de consumo con perdidas de calidad reducidas gracias al calibrado imatrix, ofreciendo una amplia gama de niveles de cuantizacion desde IQ1_S (2,1 GB) hasta Q6_K (6,7 GB).

El repositorio incluye 28 variantes GGUF distintas mas el fichero imatrix, con un tamano total de 93,8 GB, y esta publicado bajo la licencia wtfpup-1.0. El idioma soportado declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.1, segun etiquetas del modelo) |
| Parametros totales | 8.030.261.312 (aproximadamente 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | wtfpup-1.0 (licencia "other", enlace a github.com/Metrix187/wtfpup) |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers |
| Tamano del repo | 93,8 GB |
| Descargas | 3806 |
| Likes | 0 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es skyuu72/Ribbon-8B, con 8.030.261.312 parametros, etiquetado como perteneciente a la familia Llama 3.1 y con referencias a Hermes-3, lo que sugiere un afinado sobre una base derivada de Llama 3.1 (posiblemente una variante Hermes-3 de 8B). El formato de prompt es ChatML. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La aportacion especifica de esta publicacion es la cuantizacion con imatrix (metodo i1) realizada por mradermacher. El fichero imatrix permite calibrar la cuantizacion ponderando la importancia de cada tensor, lo que mejora la perplejidad de las cuantizaciones de baja precision frente a las cuantizaciones estaticas equivalentes. La model card indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y que las cuantizaciones i1 se comparan favorablemente con las estaticas (por ejemplo, i1-Q6_K se describe como "practicamente como Q6_K estatico"). Tambien se ofrecen cuantizaciones estaticas en el repositorio hermano mradermacher/Ribbon-8B-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay e interpretacion de personajes.
- Estilo de personaje con tematicas declaradas de yandere, dark-romance y psychological-horror, segun las etiquetas del modelo.
- Formato de prompt ChatML, compatible con frontends conversacionales como SillyTavern.
- Soporte de conversaciones multi-turno (longitud de contexto concreta no disponible).
- Capacidad de razonamiento, codigo, matematicas, vision, tool calling y agentes: no disponible en la informacion proporcionada; el modelo esta orientado a chat conversacional.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Roleplay conversacional en local con SillyTavern: el modelo esta afinado para interpretar personajes con matices psicologicos y romanticos oscuros, y su formato ChatML encaja directamente con los frontends de roleplay; las cuantizaciones Q4_K_M (5,0 GB) permiten ejecutarlo en GPU de consumo.
- Personajes interactivos en juegos narrativos: puede integrarse como motor de dialogo de personajes con personalidad definida en un juego de ficcion interactiva, usando la cuantizacion Q5_K_M (5,8 GB) para mayor fidelidad de estilo.
- Prototipado de experiencias de chat tematicas: para desarrolladores que quieran experimentar con narrativas de terror psicologico o romance oscuro sin depender de APIs externas, las cuantizaciones IQ3_M (3,9 GB) o Q4_K_S (4,8 GB) ofrecen un equilibrio razonable entre calidad y recursos.
- Investigacion sobre estilos de personaje y seguridad conversacional: el modelo sirve como caso de estudio de afinado hacia estilos intensos (yandere) y permite evaluar comportamientos en entornos controlados.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ2_M (3,0 GB) e IQ3_XS (3,6 GB) permiten ejecutar el modelo en GPUs de 4-6 GB, aunque con perdida de calidad documentada por el autor.
- Generacion de ficcion y dialogos creativos en ingles: el modelo puede asistir en la redaccion de escenas dialogadas con tono oscuro, aprovechando su especializacion en narrativa de personaje.
- Benchmarking de cuantizaciones: el fichero imatrix y la amplia gama de niveles (de IQ1_S a Q6_K) permiten comparar el impacto de la cuantizacion en la calidad de un modelo de roleplay de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto y KV cache):
  - i1-IQ1_S (2,1 GB): aproximadamente 3-4 GB de VRAM.
  - i1-IQ2_M (3,0 GB): aproximadamente 4-5 GB de VRAM.
  - i1-IQ3_M (3,9 GB): aproximadamente 5-6 GB de VRAM.
  - i1-Q4_K_M (5,0 GB): aproximadamente 6-7 GB de VRAM.
  - i1-Q5_K_M (5,8 GB): aproximadamente 7-8 GB de VRAM.
  - i1-Q6_K (6,7 GB): aproximadamente 8-9 GB de VRAM.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4_K_M o superiores. En GPUs de datacenter (A100, H100) se puede ejecutar en precision completa o cuantizaciones altas con contextos largos.
- Cabe en consumer GPU: si, desde GPUs de 4 GB con cuantizaciones IQ2/IQ3 (calidad reducida) hasta GPUs de 8-12 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui y SillyTavern (via backend GGUF). El modelo base en transformers puede servirse con vLLM o TGI, pero las cuantizaciones GGUF estan pensadas para llama.cpp y derivados.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ribbon-8B-i1-GGUF (este) | 8,03B | no disponible | Roleplay oscuro (yandere, terror psicologico), solo ingles | wtfpup-1.0 | GGUF en Hugging Face; base en skyuu72/Ribbon-8B |
| Ribbon-8B-GGUF (mradermacher) | 8,03B | no disponible | Mismo modelo, cuantizaciones estaticas | wtfpup-1.0 | GGUF en Hugging Face |
| Modelos Llama 3.1 8B genericos | 8B | 128K (segun Llama 3.1) | Proposito general, multilingue | Llama 3.1 Community License | Amplia disponibilidad |
| Hermes-3-Llama-3.1-8B | 8B | 128K (segun Llama 3.1) | Instrucciones y chat general | Llama 3.1 Community License | Amplia disponibilidad |

La comparativa se limita a referencias de la misma familia (Llama 3.1 8B y Hermes-3) porque la informacion proporcionada no incluye datos de rendimiento ni contexto del modelo Ribbon-8B que permitan una comparacion cuantitativa. No se dispone de benchmarks que confirmen el rendimiento relativo frente a otros modelos de roleplay de 8B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; el afinado hacia tematicas yandere y terror psicologico puede producir respuestas intensas o perturbadoras, por lo que no es adecuado para publico general sin filtrado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de 8B orientado a roleplay, es esperable un riesgo relevante en tareas factuales.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion proporcionada; no asumir 128K aunque la base sea Llama 3.1 sin verificacion.
- Limitaciones de idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia wtfpup-1.0 es una licencia "other" personalizada; es necesario revisar el texto en github.com/Metrix187/wtfpup antes de cualquier uso comercial. No se puede asumir permisividad comercial.
- Cuantizaciones de baja precision: el propio autor advierte que IQ1_S es "para desesperados", IQ1_M "mayormente desesperado", Q2_K_S "calidad muy baja" e IQ3_XXS "calidad inferior". Para uso en produccion se recomienda Q4_K_M o superior.
- Caveat de produccion: el modelo esta orientado a roleplay y conversacion; no hay evidencia de soporte de tool calling, agentes o capacidades de codigo, y no deberia emplearse en tareas que requieran fiabilidad factual sin validacion.
- El repositorio no tiene likes (0) y 3806 descargas; la adopcion es limitada y no hay evaluaciones independientes publicadas en la informacion disponible.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/Ribbon-8B-i1-GGUF
- Modelo base: https://huggingface.co/skyuu72/Ribbon-8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Ribbon-8B-GGUF
- Pagina de descargas y vision general: https://hf.tst.eu/model#Ribbon-8B-i1-GGUF
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/
