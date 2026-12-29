# FabrykaAI/Slayer2B-R-CPT

## Resumen

Slayer 2B (1.12-R) CPT base es un punto de control de preentrenamiento continuado (CPT) publicado por FabrykaAI (repositorio alojado tambien bajo el espacio SlayerLab). Se trata de un modelo de lenguaje de tipo transformer, denso, de 1.740.959.269 parametros con embeddings atados, obtenido mediante depth up-scaling del modelo Slayer 1B 1.12 (20 capas, 948M de parametros) hasta 38 capas siguiendo la metodologia de LLaMA Pro (arXiv:2401.02415), seguido de un breve reentrenamiento de "curacion" sobre 485,5M de tokens.

El modelo no esta afinado por instrucciones: es un modelo base de completado de texto orientado a investigacion y a servir como punto de partida para un SFT posterior, que el autor distribuye en un repositorio separado (SlayerLab/Slayer2B-R-SFT). Su interes actual reside en que documenta de forma abierta y verificable (checksums SHA-256 de cada fichero, procedencia por fuente con revisiones fijadas, decontaminacion por 13-gramas contra los conjuntos de evaluacion y enmascarado de datos personales) una receta completa de escalado de profundidad y preentrenamiento continuado ejecutada en 8 GPU NVIDIA H200 en aproximadamente 3,3 horas de reloj.

El contexto es de 32.768 tokens con un tokenizador propio denominado Slayer v6 de 32.768 entradas, y los idiomas declarados son polaco e ingles, con un mix de datos fuertemente sesgado hacia polaco (FinePDFs PL, FineWeb-2 PL), libros de dominio publico, matematicas y codigo Python educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), 38 capas, d=2048, 16 cabezas / 4 cabezas KV (GQA), SwiGLU con expansion x2.667, RMSNorm, RoPE theta=4e6, QK-norm, value residual |
| Parametros totales | 1.740.959.269 (embeddings atados, `head.weight` = `tok.weight`) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (el autor publica exportacion en float32 de 6.963.873.772 bytes; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | polaco (pl) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32) junto con `config.json`, `tokenizer.json`, `load_slayer.py` y `train_gpt_ref_r23.py` |
| Tokenizador | Slayer v6, 32.768 tokens, id 0 es fin de texto |
| Modelo base | SlayerLab/Slayer1B-1.12-checkpoints (step-04630, 20 capas) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, atencion con query/key normalized (QK-norm), RoPE con theta de 4e6 y un mecanismo de value residual. La atencion usa 16 cabezas de consulta y 4 de clave/valor (GQA) sobre una dimension de modelo de 2048. El modelo no es una arquitectura nativa de Hugging Face `transformers`: la carga se realiza con el codigo incluido en el repositorio (`load_slayer.py`), y el autor indica que el export produce logits identicos a los del checkpoint de entrenamiento (max |delta| = 0).

El entrenamiento consta de dos fases. Primero, un depth up-scaling que preserva la funcion: tras cada uno de los bloques originales 1 a 18 (indexado desde 0; los bloques 0 y 19 permanecen unicos) se inserta una copia del bloque con sus proyecciones de salida `attn.proj` y `mlp.down` inicializadas a cero, de modo que cada bloque nuevo aporta exactamente 0 al flujo residual y el modelo de 38 capas computa inicialmente la misma funcion que el de 20 capas; los bloques nuevos ocupan los indices pares 2, 4, ..., 36. Segundo, un preentrenamiento continuado sobre un paquete de 517,8M de tokens (`cpt112b`, semilla 20261225), del que se consume una pasada de los primeros 485,5M tokens en 463 pasos de 1.048.576 tokens (32 x 32.768, acumulacion de gradiente 4). El mix de datos de entrenamiento es: FinePDFs PL 18,3%, Project Gutenberg 16,5%, arXiv math 14,4%, FineWeb-2 PL 12,3%, DOAB 11,2%, Stack-Edu Python 10,1%, FineMath 7,4%, FineWeb-Edu 7,4% y tareas de logica en polaco 2,4%.

La optimizacion combina Muon (learning rate 0,02) para matrices con AdamW (6e-4 descendente a 6e-5), schedule WSD, 46 pasos de calentamiento, 20% de decaimiento, weight decay 0,1, gradient clipping de 1,0 y activation checkpointing. Se ejecuto en 8 GPU NVIDIA H200 (instancias spot) en unas 3,3 horas de reloj, incluyendo una preempcion y reanudacion desde el paso 368. La perdida de validacion bajo de 1,9583 (paso 46) a 1,9407 (paso 460), con casi toda la mejora concentrada en la fase de decaimiento del learning rate. Los pesos de los bloques insertados se alejaron de cero durante el CPT (por ejemplo, la norma de Frobenius de `attn.proj` del bloque 2 paso de 0 a 38,5 en el paso 138), lo que confirma que la profundidad nueva se entreno. La procedencia de datos fija revisiones concretas de `Lolita67/math-code-en`, `common-pile/project_gutenberg_filtered`, `common-pile/doab_filtered`, `HuggingFaceFW/finepdfs-edu`, `HuggingFaceFW/fineweb-2`, `HuggingFaceFW/fineweb-edu` y `SlayerLab/slayer-pl-logika-2b`, con lista de licencias permitidas por fuente, enmascarado de PII y decontaminacion por 13-gramas mas coincidencia de subcadenas contra los conjuntos de evaluacion.

## Capacidades

- Generacion de texto autoregresiva en modo completado, con ventana de hasta 32.768 tokens.
- Modelado de lenguaje en polaco e ingles, con enfasis declarado en polaco segun la composicion del mix de CPT.
- Razonamiento matematico basico y avanzado derivado de datos de arXiv math y FineMath.
- Generacion de codigo Python de caracter educativo (Stack-Edu Python), orientada a completado y no a asistencia.
- Dominio de texto narrativo y literario de libros de dominio publico (Project Gutenberg y DOAB).
- Tareas de logica en polaco presentes de forma explicita en el mix (2,4% de los tokens de entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni modo de razonamiento con etiquetas think: es un modelo base sin ajuste por instrucciones.

## Casos de uso

- Investigacion sobre depth up-scaling: servir como referencia reproducible y con checksums para medir el efecto de insertar bloques con proyecciones de salida nulas y entrenarlos posteriormente con CPT en un presupuesto reducido (463 actualizaciones, 485,5M tokens).
- Punto de partida para SFT propio: el autor publique un checkpoint afinado en SlayerLab/Slayer2B-R-SFT como referencia; un equipo puede reutilizar este base y aplicar su propio pipeline de instrucciones o DPO sobre el, aprovechando la licencia Apache-2.0.
- Completado de texto en polaco para dominios editoriales y academicos: con 32.768 tokens de contexto puede continuar secciones largas de documentos, articulos o capitulos manteniendo coherencia local sobre los dominios presentes en el mix (PDF educativos, libros, articulos de arXiv).
- Modelado y continuacion de codigo Python educativo: util para experimentos de autocompletado o de generacion de ejercicios en un entorno controlado de investigacion, no para asistencia interactiva en produccion.
- Experimentos de preentrenamiento continuado de bajo coste: la receta completa (Muon + AdamW, WSD, 8x H200, 3,3 horas) sirve como plantilla para calibrar hiperparametros de CPT sobre un corpus pequeno y bien documentado en licencias.
- Evaluacion de higiene de datos: el pipeline de enmascarado de PII (PESEL, NIP, REGON, tarjetas, cuentas bancarias, SSN, correos y telefonos) y de decontaminacion por 13-gramas puede estudiarse como caso de referencia en auditorias de datasets.
- Base para investigacion comparativa de optimizadores: permite replicar y comparar Muon frente a AdamW en un regimen de CPT corto con una perdida de validacion trazada paso a paso (1,9583 a 1,9407).
- Generacion de texto literario y de referencia en dominio publico: completado de pasajes de estilo clasico a partir de Gutenberg y DOAB en ingles y polaco, como banco de pruebas de perplexidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de evaluacion proporcionado es la perdida de validacion durante el CPT, que paso de 1,9583 en el paso 46 a 1,9407 en el paso 460. El autor remite a la model card de `SlayerLab/Slayer2B-R-SFT` para la tabla de evaluacion del modelo afinado.

## Requisitos de hardware

- VRAM estimada para inferencia: con los pesos en float32 que se distribuyen (6.963.873.772 bytes, unos 6,5 GiB de pesos), se requiere aproximadamente 7-8 GB de VRAM como minimo solo para los pesos, mas la cache KV. Con la configuracion de 38 capas, 4 cabezas KV y d de cabeza 128 (2048/16), la cache KV para 32.768 tokens de contexto completo necesita del orden de varios GB adicionales por secuencia, lo que eleva el requisito real a decenas de gigabytes si se batchea o se usa el contexto completo.
- GPU recomendadas: el entrenamiento se ejecuto en 8x NVIDIA H200 (spot). Para inferencia, el autor solo documenta carga en CPU en float32 mediante `load_slayer.load(".")`, en modo eval.
- Consumer GPU: el modelo cabe en terminos de pesos en tarjetas con 12-16 GB o mas (por ejemplo, RTX 4090 de 24 GB, RTX 3090) si se ejecuta en float32 sin contexto largo; no se documentan cuantizaciones oficiales que reduzcan aun mas el requisito.
- Opciones de despliegue: no es una arquitectura `transformers` estandar, por lo que no se puede usar vLLM, TGI, llama.cpp ni Ollama directamente; el despliegue documentado es mediante el codigo propio del repo (`load_slayer.py` y `train_gpt_ref_r23.py`) con `tokenizers.Tokenizer.from_file("tokenizer.json")`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slayer 2B (1.12-R) CPT base | 1.740.959.269 | 32.768 | pl, en | Apache-2.0 | Hugging Face, codigo de carga propio |
| Slayer 1B 1.12 (modelo de partida) | 948M | no disponible en la informacion | pl, en (inferido de la misma familia) | no disponible en la informacion | SlayerLab/Slayer1B-1.12-checkpoints |
| Slayer 2B-R SFT (modelo afinado) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | SlayerLab/Slayer2B-R-SFT |
| LLaMA Pro (metodo de referencia) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible (arXiv:2401.02415) | Articulo |

Comparativa de rendimiento: no disponible, ya que no se han publicado resultados de benchmarks de este checkpoint.

## Limitaciones y advertencias

- Modelo base experimental de completado de texto: no esta afinado por instrucciones y no debe usarse como asistente conversacional; el propio autor lo califica de "not an assistant".
- El CPT de curacion es muy corto (463 actualizaciones), por lo que las capacidades del modelo dependen en gran medida del checkpoint de partida de 20 capas.
- El autor advierte que en su panel de agentes e instrucciones el modelo presenta un comportamiento deficientemente alineado; remite a la model card de Slayer2B-R-SFT para la advertencia de despliegue.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de factualidad, verdad o robustez.
- Idiomas limitados a polaco e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La arquitectura no es compatible con `transformers`, vLLM, TGI o llama.cpp, lo que restringe el despliegue a codigo propio y limita el soporte de ecosistema.
- Licencia Apache-2.0, permisiva para uso comercial, pero los datos de origen incluyen fuentes con condiciones propias (Common Crawl ToU, ODC-By 1.0, CC BY 3.0/4.0); el autor declara haber aplicado listas de licencias permitidas por fuente.
- Se enmascararon datos personales y secretos, pero no puede garantizarse la ausencia total de PII residual en un corpus de centenares de millones de tokens.
- Creado y actualizado el 2026-12-29 con 0 descargas y 0 likes, sin validacion externa ni evaluaciones por parte de terceros.
- El autor recomienda verificar los SHA-256 listados en `SHA256SUMS` antes de cargar los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FabrykaAI/Slayer2B-R-CPT
- Modelo base en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.12-checkpoints
- Modelo afinado (referencia del autor): https://huggingface.co/SlayerLab/Slayer2B-R-SFT
- Dataset de referencia: https://huggingface.co/datasets/SlayerLab/Slayer1B-1.12-32k-data
- Dataset de logica en polaco: https://huggingface.co/datasets/SlayerLab/slayer-pl-logika-2b
- Dataset math-code-en: https://huggingface.co/datasets/Lolita67/math-code-en
- Dataset project_gutenberg_filtered: https://huggingface.co/datasets/common-pile/project_gutenberg_filtered
- Dataset doab_filtered: https://huggingface.co/datasets/common-pile/doab_filtered
- Dataset finepdfs-edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Articulo de LLaMA Pro (metodo de depth up-scaling): https://arxiv.org/abs/2401.02415
