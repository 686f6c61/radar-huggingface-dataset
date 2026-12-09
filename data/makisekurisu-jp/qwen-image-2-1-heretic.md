# makisekurisu-jp/Qwen-Image-2.1-Heretic

## Resumen

Qwen-Image-2.1-Heretic es un ajuste fino (finetune) del modelo de difusion Qwen-Image-2.1 de Alibaba Qwen, publicado por el usuario makisekurisu-jp en Hugging Face. Se distribuye como un unico archivo de difusion (diffusion-single-file) empaquetado para su uso directo en ComfyUI, lo que simplifica su integracion en flujos de trabajo de generacion de imagenes sin necesidad de cargar el pipeline completo del modelo original.

La caracteristica distintiva del modelo es su orientacion "heretic": el autor lo presenta junto a un ecosistema de codificadores de texto y potenciadores de prompt sin censura (uncensored), lo que sugiere que el ajuste busca reducir los filtros de contenido del modelo base. El repositorio incluye referencias a codificadores de texto alternativos como Qwen3-VL-4b-Heretic-ComfyUI y variantes int8 de codificadores de texto, pensados para sustituir los componentes originales del pipeline.

El modelo acumula mas de 17.000 descargas y un tamano de repositorio de 86,1 GB, coherente con pesos de difusion de gran tamano. La licencia es qwen-research, heredada del modelo base, lo que impone restricciones relevantes para uso comercial. No se dispone de informacion publica sobre arquitectura interna, numero de parametros ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion (modelo de imagen), single-file para ComfyUI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible (el ecosistema referenciado incluye variantes int8 de codificadores de texto) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (other) |
| Formato de pesos | diffusion-single-file (compatible con ComfyUI) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El modelo se distribuye como un unico archivo de difusion para ComfyUI, lo que implica que los pesos estan empaquetados en un formato listo para cargar en el nodo de difusion de dicho entorno, sin separar componentes como el VAE o el codificador de texto. El modelo base es Qwen/Qwen-Image-2.1, un modelo de generacion de imagenes de la familia Qwen, del que no se detallan en la informacion disponible ni el numero de parametros ni el esquema de entrenamiento.

El ajuste "Heretic" sugiere un proceso de fine-tuning orientado a eliminar o atenuar los mecanismos de rechazo y filtrado del modelo original, probablemente mediante entrenamiento adicional con datos que el modelo base rechazaria. El autor referencia codificadores de texto alternativos sin censura y potenciadores de prompt, lo que indica que el flujo completo recomendado sustituye el codificador de texto original por variantes afinadas para evitar filtros. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) mediante el pipeline de difusion de Qwen-Image-2.1.
- Integracion directa en ComfyUI como archivo unico de difusion, con flujos de trabajo basados en nodos.
- Compatibilidad con codificadores de texto alternativos sin censura (Qwen3-VL-4b-Heretic-ComfyUI, variantes int8) para ampliar el rango de prompts aceptados.
- Soporte de potenciacion de prompt mediante plantillas y herramientas externas referenciadas por el autor (prompt_rewrite de QwenLM y MOSS-Image prompt enhancer).
- Orientacion a la reduccion de filtros de contenido, lo que permite generar imagenes para prompts que el modelo base rechazaria.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues explicitas.

## Casos de uso

- Generacion de ilustracion conceptual en estudios creativos: el modelo puede producir imagenes a partir de descripciones detalladas dentro de ComfyUI, integrándose en flujos de trabajo donde se encadenan nodos de preprocesado y postprocesado.
- Prototipado visual para videojuegos y narrativa: permite generar arte conceptual de personajes y escenarios con prompts que el modelo base filtraria, util para explorar direcciones artisticas sin restricciones tematicas.
- Creacion de contenido editorial y editorial de ficcion: adecuado para portadas, ilustraciones de relatos y material grafico donde se requiere representar escenas adultas o controvertidas que otros modelos rechazan.
- Investigacion sobre seguridad y alineacion de modelos generativos: sirve como caso de estudio de un modelo deliberadamente descensurado para analizar como se comportan los filtros y que riesgos introduce su eliminacion.
- Automatizacion de pipelines de generacion por lotes en ComfyUI: al ser un archivo unico, se puede cargar en servidores con GPU y generar grandes volumenes de imagenes mediante la API de ComfyUI.
- Experimentacion con codificadores de texto alternativos: el ecosistema de variantes heretic e int8 permite comparar como cambia la fidelidad al prompt al sustituir el codificador original por versiones sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 86,1 GB, lo que sugiere que los pesos en precision original requieren una GPU con al menos 80 GB (A100/H100) o el uso de cuantizaciones y offloading.
- GPU recomendadas: A100 80 GB o H100 para carga completa; en consumer, RTX 4090 (24 GB) solo con cuantizacion agresiva y offloading a RAM, con latencia elevada.
- No se dispone de datos confirmados sobre si cabe en GPU de consumo sin cuantizar.
- Opciones de despliegue: ComfyUI (formato nativo del archivo), con posibilidad de usar la API de ComfyUI para automatizacion. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Heretic | no disponible | no aplica | qwen-research | Hugging Face, single-file ComfyUI | Finetune descensurado del base |
| Qwen-Image-2.1 (base) | no disponible | no aplica | qwen-research | Hugging Face | Modelo original con filtros de contenido |
| MOSS-Image | no disponible | no aplica | no disponible | GitHub (OpenMOSS) | Referenciado por el autor para potenciacion de prompt |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia qwen-research impone restricciones: no se garantiza el uso comercial libre y es necesario revisar los terminos del modelo base antes de desplegarlo en produccion.
- El ajuste "Heretic" elimina o reduce los filtros de contenido, lo que implica riesgos legales y eticos segun la jurisdiccion y el uso previsto (contenido adulto, violento o difamatorio).
- Riesgo de alucinacion visual y de baja fidelidad al prompt, especialmente con codificadores de texto alternativos no validados oficialmente.
- No se dispone de informacion sobre sesgos demograficos ni sobre la composicion del dataset de ajuste.
- El modelo es un finetune no oficial: no cuenta con el respaldo de Qwen y puede presentar degradaciones respecto al base en calidad de imagen.
- El formato single-file para ComfyUI limita la portabilidad a otros entornos de inferencia.
- No se dispone de informacion sobre idiomas soportados ni sobre el comportamiento con prompts en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makisekurisu-jp/Qwen-Image-2.1-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Plantillas de prompt de QwenLM: https://github.com/QwenLM/Qwen-Image-2.1/tree/main/prompt_rewrite/prompts
- Potenciador de prompt MOSS-Image: https://github.com/OpenMOSS/MOSS-Image/tree/main/skills/moss-image-prompt-enhancer
- Codificador de texto heretic: https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI
- Codificador de texto int8 heretic: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic-int8-convrot
- Potenciador de prompt int8: https://huggingface.co/Adahm/PE-Heretic-INT8-ConvRot-for-Qwen-Image-2.1
- Codificador de texto alternativo: https://huggingface.co/mdevoz/qwen3.5_9b_ultra_uncensored_heretic_int8_convrot
- Modelo relacionado: https://huggingface.co/diverofdark/LTX-2.5-Gemma4-12B-heretic-int8-convrot
