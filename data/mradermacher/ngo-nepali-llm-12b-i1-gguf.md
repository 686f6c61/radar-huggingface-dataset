# mradermacher/ngo-nepali-llm-12b-i1-GGUF

## Resumen

`ngo-nepali-llm-12b-i1-GGUF` es la distribucion en formato GGUF con cuantizacion imatrix del modelo `nepalgetonline/ngo-nepali-llm-12b`, un modelo de lenguaje de 12.000 millones de parametros afinado para nepalí (devanagari y romanizado), "nenglish" (mezcla nepalí-inglés) y nepalí de negocios. Lo publica mradermacher, un conocido cuantizador de la comunidad que convierte modelos base a GGUF y MLX para su ejecucion local. La model card etiqueta el modelo base con el tag `gemma4`, lo que sugiere una arquitectura de la familia Gemma, aunque no se detalla la version exacta.

El modelo resuelve un problema concreto: la escasez de LLMs abiertos con calidad razonable para nepalí, un idioma de bajos recursos. Se entrena sobre datasets publicos como `CohereLabs/aya_dataset` y `ai4bharat/Aksharantar` mediante LoRA, con licencia Apache 2.0, lo que permite uso comercial. La relevancia actual radica en que ofrece una via practica de despliegue local (GGUF con cuantizaciones desde IQ1_S hasta Q6_K) para aplicaciones en nepalí sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4` en la model card; probablemente transformer decoder-only de la familia Gemma) |
| Parametros totales | no disponible (el nombre indica 12B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien versiones estaticas en el repo hermano |
| Idiomas soportados | nepalí (devanagari), nepalí romanizado, nenglish, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), con repo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag `gemma4` y la etiqueta `library_name: transformers`. El modelo base `nepalgetonline/ngo-nepali-llm-12b` fue afinado mediante LoRA (tag `lora`) sobre un modelo de la familia Gemma, con datasets publicos de `CohereLabs/aya_dataset` (multilingue) y `ai4bharat/Aksharantar` (transliteracion y lexicon indio). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

La contribucion tecnica de esta ficha es la cuantizacion imatrix (i1) realizada por mradermacher, que usa una matriz de importancia para preservar mejor la calidad en cuantizaciones bajas (IQ2, IQ3). La model card indica que el modelo base es multimodal ("This is a vision model"), por lo que los archivos mmproj correspondientes se encuentran en el repositorio estatico `mradermacher/ngo-nepali-llm-12b-GGUF`.

## Capacidades

- Generacion de texto conversacional en nepalí (devanagari y romanizado) y nenglish.
- Comprension y generacion en ingles, segun el tag `en`.
- Capacidad multimodal (vision) indicada por la model card, con archivos mmproj en el repo estatico.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento extendido (thinking mode) ni capacidades de audio.

## Casos de uso

- Atencion al cliente en nepalí: el modelo puede gestionar conversaciones multi-turno en devanagari y nenglish, adecuado para empresas nepalesas que atienden a usuarios que mezclan idiomas.
- Traduccion y adaptacion nepalí-ingles: util para localizar contenido de negocio o documentacion tecnica entre ambos idiomas.
- Procesamiento de texto romanizado: permite trabajar con entradas de usuarios que escriben nepalí en alfabeto latino, algo comun en redes sociales y mensajeria.
- Asistencia a pymes nepalesas: generacion de correos, resumenes y borradores comerciales en nepalí de negocios.
- Educacion y tutoria: explicaciones y ejercicios en nepalí para estudiantes, aprovechando el conocimiento multilingue del modelo base.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3/IQ4 permiten ejecutar el modelo en GPUs de consumo o incluso CPU con llama.cpp, sin depender de servicios en la nube.
- Analisis de documentos con componente visual: si se usa la variante multimodal con mmproj, puede procesar imagenes con texto en nepalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de archivo GGUF): aproximadamente 3,1 GB (IQ1_S) hasta 9,9 GB (Q6_K), mas overhead de contexto y KV cache.
- Cuantizaciones recomendadas: Q4_K_M (7,5 GB) para equilibrio calidad/velocidad; IQ4_XS (6,7 GB) como alternativa de menor tamano.
- GPU recomendadas: cualquier GPU con 8-12 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 solo si se busca alto throughput con cuantizaciones mayores o el modelo sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones IQ3/Q4; en 6 GB solo con cuantizaciones IQ2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (vLLM con soporte GGUF, TGI en menor medida). Tambien hay versiones MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ngo-nepali-llm-12b-i1-GGUF | 12B (segun nombre) | no disponible | ne, en | Apache 2.0 | GGUF en HF |
| Modelos Gemma base (referencia) | 2B/7B/9B/27B segun version | no disponible | multilingue | Gemma Terms | HF |
| Otros LLMs para nepalí (p. ej. basados en Aya) | variable | no disponible | multilingue | variable | HF |

No se dispone de datos de benchmarks para comparar el rendimiento cuantitativo frente a alternativas. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datasets publicos (Aya, Aksharantar) puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: no evaluado; como todo LLM de 12B, puede generar contenido incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte de nepalí romanizado y nenglish puede ser irregular segun la calidad del fine-tuning.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `nepalgetonline/ngo-nepali-llm-12b` y de los datasets empleados.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion. La model card advierte que es un modelo de vision, por lo que sin los archivos mmproj no se aprovecha esa capacidad.
- El recuento de parametros no esta verificado; el tamano de 12B proviene del nombre del modelo.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/ngo-nepali-llm-12b-i1-GGUF
- Repositorio GGUF estatico (incluye mmproj): https://huggingface.co/mradermacher/ngo-nepali-llm-12b-GGUF
- Modelo base: https://huggingface.co/nepalgetonline/ngo-nepali-llm-12b
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#ngo-nepali-llm-12b-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
