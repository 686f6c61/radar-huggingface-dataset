# dryson/zet-2.1-pro

## Resumen

zet-2.1-pro es un modelo de generacion de codigo especializado en 3D y Three.js, desarrollado por el usuario dryson y publicado en Hugging Face. Se construye sobre Qwen3.5-4B mediante destilacion por divergencia KL contra un profesor congelado sobre un corpus de codigo 3D/Three.js, y se distribuye como checkpoint fusionado completo (shards de `model.safetensors` en bf16), no solo como adaptador LoRA, aunque el adaptador tambien se incluye en el repositorio.

El modelo amplia la capacidad del base hasta aproximadamente 5B de parametros totales (4B del base mas unos 0,80B del adaptador destilado fusionado en los pesos). Su foco son escenas 3D standalone en HTML, Three.js, activos GLB y juegos low-poly. Es relevante ahora porque cubre un nicho poco atendido por los modelos generalistas: la generacion de codigo 3D funcional y autocontenido, aunque el autor lo declara explicitamente como prototipo de investigacion sin evaluacion estandarizada.

El repositorio ocupa 21,4 GB y se distribuye en libreria transformers con pipeline de text-generation, etiquetado tambien como image-text-to-text y con model card que menciona capacidades de 3D y Three.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (no se detalla si MoE o denso) |
| Parametros totales | ~5B (4B base + ~0,80B adaptador destilado fusionado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (segun la model card); el campo de licencia del repo indica no disponible |
| Formato de pesos | safetensors (shards en bf16) + adaptador LoRA incluido en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y aplica destilacion por divergencia KL contra un profesor congelado con temperatura T=2 y peso 0,5, combinada con entropia cruzada sobre el corpus de codigo 3D. El adaptador resultante (~0,80B de parametros) se fusiona en los pesos del modelo base, produciendo un checkpoint standalone de ~5B en bf16 listo para cargar directamente con `AutoModelForCausalLM`. El repositorio incluye tambien el adaptador LoRA original en la carpeta `lora/`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es la expansion de capacidad mediante destilacion de un profesor sobre un dominio muy especifico (Three.js, GLB, activos low-poly, escenas HTML 3D) manteniendo el checkpoint fusionado para despliegue directo.

## Capacidades

- Generacion de codigo especializado en Three.js y escenas 3D standalone en HTML.
- Generacion y manipulacion de activos GLB y geometria low-poly.
- Generacion de codigo general (etiqueta `code` en el modelo).
- Conversacion y generacion de texto en pipeline text-generation.
- Etiquetado como image-text-to-text, lo que sugiere soporte de entrada multimodal, aunque no se detalla en la model card.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de escenas Three.js autocontenidas: el modelo produce HTML con codigo Three.js listo para abrir en navegador, util para prototipado rapido de demos 3D sin montar un pipeline de build.
- Creacion de activos low-poly para juegos web: genera codigo o descripciones de geometria GLB de baja poligonizacion orientadas a rendimiento en navegador.
- Prototipado de visualizaciones 3D en documentacion tecnica: integrable en editores o notebooks para generar snippets de escenas 3D a partir de descripciones en lenguaje natural.
- Asistencia en pipelines de exportacion GLB: el modelo puede generar scripts de conversion o manipulacion de activos 3D dentro de flujos de arte tecnico.
- Educacion y formacion en Three.js: sirve como generador de ejemplos didacticos de escenas 3D comentadas para cursos de graficos web.
- Iteracion rapida en herramientas internas de diseno 3D: al ser un checkpoint fusionado de ~5B, puede desplegarse en infraestructura modesta para generar variantes de escenas sin depender de APIs externas.
- Generacion de codigo general en dominios cercanos (canvas, WebGL, animacion) gracias a la base Qwen3.5-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que el modelo no ha sido evaluado en benchmarks estandarizados de codigo o agenticos (HumanEval, TerminalBench, DeepSWE) y que la calidad en escenas 3D complejas no esta garantizada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10-11 GB solo para pesos (5B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas.
- VRAM estimada con cuantizacion 4-bit (si se aplica posteriormente, no publicada): en torno a 3-4 GB de pesos, mas overhead.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16 sin problemas; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si en RTX 4090/3090 en bf16; en GPUs de 12-16 GB (RTX 4070 Ti, 4080) con cuantizacion o cuidado con el contexto.
- Opciones de despliegue: transformers (soporte nativo segun model card), vLLM y TGI si la arquitectura Qwen3.5 esta soportada por esas herramientas; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zet-2.1-pro | ~5B | no disponible | Codigo 3D / Three.js | Apache-2.0 (segun model card) | Hugging Face, checkpoint fusionado + LoRA |
| Qwen3.5-4B (base) | 4B | no disponible | Generalista | no disponible | Hugging Face |
| Modelos de codigo generalistas de ~7B (p. ej. familia Qwen-Coder) | ~7B | no disponible | Codigo general | variable | Hugging Face |

No se dispone de datos de benchmarks para comparar rendimiento numerico con alternativas. La principal diferencia frente al base Qwen3.5-4B es la especializacion en 3D/Three.js via destilacion, a costa de un aumento de parametros (~5B frente a 4B).

## Limitaciones y advertencias

- Prototipo de investigacion: el autor advierte que no hay evaluacion en benchmarks estandarizados de codigo ni agenticos.
- Calidad no garantizada en escenas 3D complejas.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B hereda los sesgos del base, no analizados en la model card.
- Riesgo de alucinacion: no evaluado; en generacion de codigo 3D puede producir APIs o patrones inexistentes de Three.js.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia: la model card declara Apache-2.0, pero el campo de licencia del repositorio aparece como no disponible; ademas, las licencias del modelo base y del dataset de destilacion siguen aplicando, lo que debe verificarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- El checkpoint fusionado en bf16 ocupa 21,4 GB en el repositorio, lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/dryson/zet-2.1-pro
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
