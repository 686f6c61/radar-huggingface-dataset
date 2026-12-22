# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_f0d90e44

## Resumen

NovoMolGen_qwen3_157m_smiles_gpe_f0d90e44 es un modelo de lenguaje quimico preentrenado por bisectgroup, especializado en generacion de moleculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3 con 158,9 millones de parametros y se distribuye en formato safetensors bajo licencia Apache 2.0, con integracion en la libreria transformers y compatibilidad con text-generation-inference.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que introduce un requisito critico de escalado en la lectura de logits (logit_mult = 384 / d_model = 0,5 para este checkpoint con d_model = 768). Sin aplicar ese multiplicador, la temperatura efectiva del muestreo es incorrecta. Por ello, la model card insiste en cargarlo mediante la utilidad load_novomolgen, que instala automaticamente el hook de escalado.

Su relevancia radica en que cubre una tarea de dominio especifico (generacion molecular) con un modelo compacto de ~159M de parametros, lo que permite inferencia en GPUs de consumo y despliegue ligero en pipelines de descubrimiento de farmacos o quimica computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3, entrenada con muP (d_base = 384) |
| Parametros totales | 158.906.112 (~159M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,5 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only derivada de Qwen3, con d_model = 768 y 158,9 millones de parametros totales. Se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que permite transferir hiperparametros entre anchuras. La lectura de logits requiere el multiplicador logit_mult = 384 / d_model = 0,5, aplicado por el hook de load_novomolgen; omitirlo produce una temperatura efectiva erronea.

El checkpoint corresponde a un preentrenamiento en la tarea de generacion de SMILES (prefijo "smiles" en el identificador). No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO. El sufijo "gpe" y el hash "f0d90e44" forman parte del identificador del checkpoint, pero su significado no esta documentado en la model card.

## Capacidades

- Generacion de texto especializada en quimica: produce cadenas SMILES validas para representar moleculas.
- Generacion molecular condicionada y no condicionada (segun el formato de prompt del dataset de entrenamiento, no detallado).
- Inferencia en modo text-generation compatible con la API de transformers y text-generation-inference.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles / no documentadas.
- Capacidades multilingues: no disponibles / no documentadas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo muestrea SMILES para construir colecciones virtuales que despues se filtran con docking o propiedades ADME; su tamano compacto permite generar millones de cadenas en una sola GPU.
- Filtrado y priorizacion en pipelines de descubrimiento de farmacos: se usa como generador de propuestas en un bucle donde un oraculo (RDKit, modelos de actividad) puntua las moleculas y realimenta el prompt.
- Aumento de datos para modelos predictivos de propiedades: se generan moleculas sinteticas para equilibrar datasets de QSAR/QSPR con regiones quimicas poco representadas.
- Prototipado rapido en entornos academicos: los ~159M de parametros caben en GPUs de consumo, lo que permite experimentar con muestreo, temperatura y prompts sin infraestructura de cluster.
- Integracion en servicios de text-generation-inference: el checkpoint es compatible con TGI y endpoints, por lo que puede exponerse como API interna para herramientas de quimica computacional.
- Evaluacion de tecnicas de entrenamiento muP: al seguir la receta muP con d_base = 384, sirve como referencia para estudiar transferencia de hiperparametros entre anchuras en modelos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~0,32 GB solo para pesos (159M x 2 bytes), mas overhead de activaciones y cache KV; en la practica, menos de 2 GB para contextos moderados.
- VRAM estimada en fp32: ~0,64 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060/4060, RTX 4090, A100 y H100 son suficientes con holgura.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (incluidas integradas con suficiente memoria compartida, aunque no recomendado).
- Opciones de despliegue: transformers (via load_novomolgen), text-generation-inference (tag text-generation-inference), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM; al ser safetensors y transformers, la conversion a GGUF seria posible pero no esta verificada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_gpe_f0d90e44 | 158,9M | no disponible | Generacion de SMILES | Apache 2.0 | Hugging Face (9 descargas) |
| Alternativas de generacion molecular (p. ej. modelos tipo ChemGPT o MolGPT) | no disponible en la informacion | no disponible | Generacion de moleculas | no disponible | no disponible |
| Qwen3 base (modelo del que deriva la arquitectura) | no disponible en la informacion | no disponible | Texto general | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Requisito critico de muP: no se debe muestrear con AutoModelForCausalLM/AutoModelForSeq2SeqLM sin aplicar logit_mult = 384 / d_model = 0,5; de lo contrario la temperatura efectiva es incorrecta. Usar siempre load_novomolgen.
- Dominio muy restringido: el modelo esta especializado en SMILES; su uso fuera de quimica computacional no esta respaldado por documentacion.
- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables: no se documenta filtrado ni validacion integrada; es necesario validar con RDKit u oraculos externos.
- Sesgos del dataset de entrenamiento: no se documenta la composicion, por lo que pueden existir sesgos hacia ciertas familias quimicas.
- Contexto e idiomas: no disponibles; no se recomienda asumir capacidades multilingues.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar atribucion y el codigo de load_novomolgen (src.utils.runtime) que no forma parte del repo de pesos.
- Popularidad muy baja (9 descargas, 0 likes) y checkpoint reciente: sin validacion comunitaria ni benchmarks publicados.
- Tamano del repo (9,5 GB) muy superior al de los pesos (~0,3 GB en fp16): puede indicar artefactos adicionales no documentados; verificar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_f0d90e44
