# mradermacher/ProCAD-spec-manager-GGUF

## Resumen

ProCAD-spec-manager es un modelo de lenguaje especializado en la generacion y gestion de especificaciones de diseno asistido por ordenador (CAD), con enfasis en el lenguaje de scripting CadQuery. Lo desarrolla isa407-procad y esta afinado mediante SFT (supervised fine-tuning) a partir de una base Qwen2.5, segun indican las etiquetas de la model card. La version aqui descrita es la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve un nicho concreto: traducir requisitos de diseno en lenguaje natural a especificaciones y scripts CAD estructurados. Con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), se situa en la categoria de modelos pequenos-medios, lo que facilita su despliegue local. La relevancia actual radica en la disponibilidad de cuantizaciones estaticas en multiples niveles (desde Q2_K hasta f16), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

La informacion publica disponible es limitada: no se detallan la longitud de contexto, la licencia, los idiomas soportados ni resultados de benchmarks. Esta ficha recoge exclusivamente los datos verificables de la model card y de los metadatos de Hugging Face, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5, segun etiquetas de la model card) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica el modelo como una derivacion de Qwen2.5, una familia de transformers decoder-only. El modelo base (isa407-procad/ProCAD-spec-manager) fue sometido a un proceso de SFT (supervised fine-tuning) orientado a tareas de CAD y CadQuery, segun las etiquetas `sft`, `cad`, `cadquery` y `spec-manager`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La version descrita es una cuantizacion estatica generada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`. La model card indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion. Se ofrecen doce variantes de cuantizacion, desde Q2_K (3,1 GB) hasta f16 (15,3 GB), lo que permite desplegar el modelo en un rango amplio de hardware.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a tareas de especificacion CAD.
- Generacion y gestion de scripts CadQuery a partir de requisitos de diseno.
- Traduccion de especificaciones de diseno en lenguaje natural a representaciones estructuradas.
- Uso conversacional multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de scripts CadQuery: el modelo convierte descripciones de piezas mecanicas en codigo CadQuery ejecutable, lo que acelera la creacion de modelos parametricos en entornos de ingenieria.
- Gestion de especificaciones de producto: dado que la etiqueta principal es `spec-manager`, se puede emplear para estructurar y mantener especificaciones tecnicas de componentes CAD en formato consistente.
- Asistencia en diseno parametrico: el modelo puede proponer variaciones de parametros (dimensiones, tolerancias) sobre una especificacion existente, facilitando la exploracion de disenos.
- Documentacion tecnica automatizada: generar descripciones textuales de modelos CAD y sus parametros a partir de los scripts, util para manuales y fichas de producto.
- Despliegue local en estaciones de ingenieria: gracias a las cuantizaciones Q4_K_S y Q4_K_M (4,6-4,8 GB), el modelo cabe en GPUs de consumo y puede ejecutarse en un portatil de trabajo sin conexion a servicios en la nube.
- Integracion en pipelines de validacion: al ser compatible con endpoints, se puede exponer como servicio interno que valide o complete especificaciones CAD antes de pasarlas a fabricacion.
- Prototipado rapido en entornos educativos: su tamano reducido y las cuantizaciones Q2_K/Q3 permiten ejecutarlo en hardware modesto para ensenar scripting CAD asistido por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q3_K_M ~3,9 GB; Q3_K_L ~4,2 GB; IQ4_XS ~4,4 GB; Q4_K_S ~4,6 GB; Q4_K_M ~4,8 GB; Q5_K_S ~5,4 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB.
- GPU recomendadas: para Q4_K_M basta una GPU de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060). Para Q8_0 se recomienda una GPU con 10-12 GB (RTX 4070, RTX 3080). Para f16 se necesita una GPU con 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0 en GPUs con 8-12 GB; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La model card referencia los README de TheBloke para el uso de GGUF y la concatenacion de archivos multiparte.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ProCAD-spec-manager (este) | ~7,6 B | no disponible | no disponible | GGUF / safetensors | Especializado en CAD/CadQuery, solo ingles |
| Qwen2.5-7B (base) | ~7,6 B | no disponible en esta ficha | no disponible | safetensors / GGUF | Modelo generalista del que deriva; no especializado en CAD |
| Alternativas CAD especializadas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos CAD comparables en la informacion proporcionada |

La comparativa con alternativas especializadas en CAD no esta disponible. Frente a su base Qwen2.5-7B, la diferencia principal es el afinado SFT para tareas de especificacion CAD, a costa de un alcance tematico mas estrecho.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen2.5, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; en dominio CAD, una especificacion o script erroneo puede traducirse en un diseno invalido, por lo que se recomienda validacion humana.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente para ingles (`en`); no se garantiza un rendimiento adecuado en castellano. La longitud de contexto no esta documentada.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada; es imprescindible verificar la licencia del modelo base (isa407-procad/ProCAD-spec-manager) y de Qwen2.5 antes de un uso comercial.
- Caveats para produccion: las cuantizaciones de baja calidad (Q2_K, Q3_K) pueden degradar la precision en la generacion de codigo CadQuery; para produccion se recomienda Q5_K_M o superior. Las cuantizaciones ponderadas/imatrix no estaban disponibles, lo que puede afectar la calidad relativa frente a otras distribuciones GGUF.
- El modelo es una cuantizacion de terceros (mradermacher), no la version oficial del autor original; para maxima fidelidad conviene consultar el repositorio base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ProCAD-spec-manager-GGUF
- Modelo base: https://huggingface.co/isa407-procad/ProCAD-spec-manager
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ProCAD-spec-manager-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
