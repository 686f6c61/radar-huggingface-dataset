# love-harry/LLMTaste-Qwen3.5-2B

## Resumen

LLMTaste-Qwen3.5-2B es un adaptador LoRA multimodal sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario love-harry, que dota al modelo de capacidades de percepcion quimica de sabor y aroma. El adaptador combina una representacion vectorial unificada de 270 dimensiones (256 de aroma volatil, 8 de sabor basico no volatil y 6 de textura en boca) con un motor de quimica en PyTorch puro que incluye modelos POM-MPNN, Taste-MPNN y CheMix, junto con 31.573 moleculas codificadas, 1.845 ingredientes FEMA GRAS y 400 ingredientes hub de FlavorGraph.

El sistema es bidireccional: el token especial `<|taste_in|>` permite inyectar un vector de sabor en el modelo para generar descripciones sensoriales, y el token `<|taste_out|>` permite decodificar el estado oculto final de vuelta a un vector de 270 dimensiones. El adaptador pesa aproximadamente 66 MB (LoRA r=8 mas TasteEncoder y TasteDecoder) y la libreria quimica unos 81 MB. La variante publicada es `v3_balanced`, resultado de un merge WiSE-FT con alfa=0.55 entre `v3_polished` y `v3_savory`.

Es relevante porque demuestra una aplicacion poco comun de los LLM multimodales: la modelizacion computacional del sabor y el aroma aplicada a ciencia de alimentos, formulacion inversa de sabores y analisis sensorial asistido por IA, todo sobre un modelo base de solo 2B parametros y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=8) + TasteEncoder/TasteDecoder sobre Qwen3.5-2B multimodal (image-text-to-text) |
| Parametros totales | No disponible (adaptador ~66 MB; modelo base Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y PyTorch; bundle NumPy para CPU) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), .pt (PyTorch), .npz/.parquet/.npy (motor quimico) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-2B mediante PEFT/LoRA con rango 8, e incorpora dos componentes propios: un `TasteEncoder` que proyecta el vector unificado de 270 dimensiones mas una mascara de segmento de 3 dimensiones en K=8 tokens blandos fisicamente particionados (4 de aroma, 2 de sabor basico y 2 de textura) mediante un hook en el forward de `embed_tokens`; y un `TasteDecoder` de tres cabezas que decodifica el estado oculto final tras `<|taste_out|>` de vuelta al vector de 270 dimensiones. El vector de 270D se compone de `[0:256]` embedding de aroma volatil L2-normalizado de POM-MPNN/CheMix (138 descriptores odoriferos), `[256:264]` sabor basico no volatil de 8 dimensiones (sweet, sour, bitter, salty, umami, tasteless, astringent, pungent) y `[264:270]` textura fisica en boca de 6 dimensiones (temperature, viscosity, chewiness, crispness, carbonation, richness).

El entrenamiento se apoya en datasets publicos: OpenPOM GS-LF (MIT), POMMix (MIT), Pyrfume FlavorDB y FEMA GRAS (MIT), FlavorGraph (Apache-2.0) y ChemTastesDB v2.1 (CC BY 4.0). La variante `v3_balanced` se obtiene mediante un merge WiSE-FT con alfa=0.55 entre dos adaptadores previos (`v3_polished` y `v3_savory`). El motor quimico de capa 1 incluye modelos POM-MPNN, Taste-MPNN y CheMix entrenados sobre moleculas e ingredientes codificados, y se ofrece tambien un bundle en NumPy puro para despliegue sin PyTorch en entornos serverless o CPU. No se especifica el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de descripciones sensoriales de sabor, aroma y textura a partir de texto o imagen de alimentos.
- Mapeo bidireccional entre texto/imagen y un vector de sabor de 270 dimensiones.
- Decodificacion de vectores de sabor a descripciones textuales mediante el token `<|taste_out|>`.
- Inyeccion de vectores de sabor en la generacion mediante el token `<|taste_in|>` (incluye pruebas contrafactuales de "blind tasting").
- Formulacion inversa de sabores con ingredientes FEMA GRAS a partir de un vector objetivo.
- Analisis de moleculas y descriptores odoriferos (138 descriptores) mediante POM-MPNN y CheMix.
- Prediccion de sabor basico no volatil (8 categorias) y textura en boca (6 dimensiones).
- Capacidades multimodales heredadas de Qwen3.5-2B (image-text-to-text, M-RoPE).
- Capacidades de chat general del modelo base, con control para no emitir tokens de sabor en prompts no alimentarios (0/2 emisiones espurias reportadas).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis sensorial asistido por IA en ciencia de alimentos: dado un plato descrito en texto o una foto, el modelo genera un vector de sabor de 270D y una descripcion sensorial estructurada, util para prototipado rapido de recetas y control de calidad.
- Formulacion inversa de sabores: a partir de un vector objetivo de aroma y sabor, el motor quimico propone combinaciones de ingredientes FEMA GRAS, acelerando el trabajo de flavoristas en desarrollo de productos.
- Pruebas contrafactuales de percepcion ("blind tasting"): el sistema permite inyectar un vector de sabor distinto al declarado y comprobar si el modelo detecta la incoherencia, aplicable a auditoria de etiquetado o investigacion de percepcion.
- Educacion y divulgacion gastronomica: el adaptador puede explicar por que un plato sabe a lo que sabe, desglosando aroma, sabor basico y textura, con soporte multilingue zh/en.
- Investigacion en representaciones multimodales: el esquema de tokens blandos particionados fisicamente (aroma/sabor/textura) sirve como caso de estudio para inyectar modalidades no textuales en LLM.
- Despliegue ligero en CPU/serverless: el bundle NumPy puro permite ejecutar la capa quimica sin PyTorch en entornos con recursos limitados, integrable en pipelines de analisis de ingredientes.
- Analisis de imagenes de alimentos: con el encoder visual congelado de Qwen3.5-2B y M-RoPE, el modelo puede estimar perfiles de sabor a partir de fotos, aunque con mayor ruido que con descripciones textuales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| aroma_cos (validacion) | 0.9596 |
| taste_mae (validacion) | 0.0459 |
| texture_mae (validacion) | 0.0697 |
| POM-MPNN aroma val macro-AUC | 0.845 |
| Sabor basico val macro-AUC | 0.904 |
| Ciclo strawberry boba sim_to_classic_gt | 0.8545 |
| Ciclo strawberry boba temp | 0.08 (ice-cold) |
| Ciclo strawberry boba descriptores | fruity / green / sweet |
| OOD savory broth umami | 0.80 |
| OOD savory broth salty | 0.39 |
| OOD savory broth sweet | 0.18 |
| OOD savory broth temp | 0.92 |
| OOD savory broth viscosity | 0.21 |
| OOD savory broth Top POM | nutty / roasted / meaty / green / vegetable |
| Deteccion contrafactual | Correcta (rechaza etiqueta falsa con vector de cilantro picante) |
| Olvido en chat general | 0 / 2 emisiones espurias de `<|taste_out|>` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa ~66 MB y el motor quimico ~81 MB, sobre el modelo base Qwen3.5-2B (2B parametros), lo que en cuantizacion de 4 bits situaria la inferencia en torno a 2-3 GB de VRAM, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible; por tamano del modelo base (2B) es plausible en GPUs consumer de gama media-alta, pero no se confirma.
- Opciones de despliegue: el repositorio oficial (github.com/lingr25/llmtaste) ofrece instalacion via `pip install -e ".[qwen,serve]"` y un bundle NumPy puro para despliegue serverless/CPU sin PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de adaptadores de sabor/aroma sobre LLM multimodales. Como referencia del modelo base, Qwen/Qwen3.5-2B es un modelo multimodal image-text-to-text de 2B parametros con licencia Apache-2.0, pero no se dispone de datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sin SFT multimodal de imagen-sabor: la inferencia sobre imagenes depende del encoder visual congelado de Qwen3.5-2B alineado a semantica textual, por lo que las estimaciones visuales de sabor pueden ser mas ruidosas que las descripciones textuales explicitas.
- Modelo base pequeno (2B) y sesgos de dataset: platos muy nicho o regionales fuera de las ~80 familias de recetas curadas pueden derivar hacia priors frecuentes de entrenamiento (por ejemplo, nutty/green/fruity).
- Agregacion de ingredientes en capa 1: los ingredientes hub de FlavorGraph agregan cientos de volatiles co-ocurrentes, por lo que ingredientes crudos suaves pueden retener puntuaciones de fondo green/fruity notables si no estan anclados por odorantes clave.
- Aviso de seguridad: el sistema es una estimacion sensorial computacional; aunque filtra compuestos peligrosos y usa FEMA GRAS, las formulaciones quimicas inversas NO estan certificadas para seguridad alimentaria ni son recetas directamente consumibles. Los compuestos aromaticos traza requieren dilucion profesional y limites regulatorios en ppm.
- Idiomas limitados a chino e ingles; no se menciona soporte de castellano.
- Licencia Apache-2.0 permite uso comercial, pero las formulaciones generadas deben someterse a validacion regulatoria independiente.
- Riesgo de alucinacion en descripciones sensoriales de platos fuera de la distribucion de entrenamiento, segun los propios sesgos de dataset declarados.
- Longitud de contexto no especificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/love-harry/LLMTaste-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de codigo y documentacion: https://github.com/lingr25/llmtaste
- OpenPOM GS-LF: https://huggingface.co/datasets/BioMachineLearning/openpom
- POMMix: https://huggingface.co/datasets/chemcognition-lab/pom-mix
- Pyrfume FlavorDB y FEMA GRAS: https://github.com/pyrfume/pyrfume-data
- FlavorGraph: https://github.com/lamypark/FlavorGraph
- ChemTastesDB v2.1: https://zenodo.org/records/15051366
