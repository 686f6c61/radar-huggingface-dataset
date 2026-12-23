# modelcracker/Zero-Dollar-InifX-V1-Base

## Resumen

Zero-Dollar-InifX-V1-Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 211.080.244.768 parametros totales, publicado por el usuario modelcracker en Hugging Face. Se trata de un derivado del modelo base zai-org/GLM-4.5-Air-Base: segun la model card, el autor reorganizo los expertos del GLM preentrenado de Z.ai sin realizar entrenamiento adicional (coste de formacion adicional de 0 dolares) y publico los pesos resultantes en 124 shards en BF16 (422,16 GB). El repositorio completo ocupa 643,1 GB.

El modelo se presenta como una alternativa experimental a InfiX-V1-Base, un modelo de 209B parametros entrenado desde cero por InfiX. La model card documenta un analisis forense de InfiX-V1-Base en el que se comparan su tokenizador, su cargador de pesos y las dimensiones de sus matrices con las de DeepSeek-V4, StepFun Step-3.5-Flash, Xiaomi MiMo-V2.5-Base y Z.ai GLM-4.5-Air-Base. En las pruebas locales del autor, Zero-Dollar-V1-Base resolvio 37 problemas de codigo mas que InfiX-V1-Base, aunque quedo 1,74 puntos por detras en 12 benchmarks seleccionados tras la evaluacion y 5,79 puntos por detras en los 23 benchmarks completos.

Es relevante ahora porque plantea una pregunta metodologica sobre la evaluacion de modelos base: hasta que punto una diferencia en un leaderboard refleja capacidad de resolver problemas frente a familiaridad con el formato del examen. La model card reporta que, sobre las mismas 128 preguntas, InfiX paso de estar 11 por detras a 29 por delante al cambiar la forma de presentar y puntuar las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `glm4_moe`, `mixture-of-experts`, `custom-code`) |
| Parametros totales | 211.080.244.768 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (124 shards, 422,16 GB; repo de 643,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture-of-experts identificado en los metadatos como `glm4_moe`, derivado de zai-org/GLM-4.5-Air-Base. La model card indica que el modelo se obtiene reorganizando los expertos del GLM preentrenado de Z.ai, sin entrenamiento adicional: el coste de formacion adicional declarado es de 0 dolares. No se especifican en la informacion disponible el numero de capas, el numero de expertos enrutados y compartidos, la dimension de atencion ni el regimen de atencion (completa frente a local) del modelo resultante.

El contexto tecnico del proyecto procede del analisis de InfiX-V1-Base incluido en la model card. En ese analisis se documenta que el tokenizador de InfiX coincide byte a byte con el de DeepSeek-V4 (6.367.146 bytes y 127.741 reglas de merge en el mismo orden), que su cargador reproduce 18 lineas del codigo de StepFun Step-3.5, que las dimensiones de atencion coinciden con las de Xiaomi MiMo-V2.5-Base y que las dimensiones de los expertos coinciden con las de Z.ai GLM-4.5-Air-Base (4.096 y 1.408, con 17.301.504 parametros por experto). La model card tambien senala que la primera version de Transformers no podia cargar los pesos de InfiX. No se indica si Zero-Dollar-V1-Base requiere codigo personalizado (`custom_code`) para su carga, aunque la etiqueta aparece en los metadatos.

## Capacidades

- Generacion de texto en ingles y chino.
- Modelo de tipo base: la model card no documenta ajuste por instrucciones, RLHF ni DPO.
- Razonamiento y resolucion de problemas de codigo: la model card reporta que supero a InfiX-V1-Base en 37 problemas de codigo en pruebas locales del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos.
- Capacidades especiales (modo de razonamiento con etiquetas think, vision, audio): no disponible en la informacion proporcionada.
- Compatibilidad declarada con SGLang (etiqueta `sglang` en los metadatos).

## Casos de uso

- Evaluacion de modelos base: el modelo sirve como referencia experimental para estudiar cuanto de una puntuacion en benchmarks depende del formato de presentacion y puntuacion de las respuestas, tal como documenta la model card con el experimento de las 128 preguntas.
- Investigacion sobre procedencia de modelos: al ser un derivado de GLM-4.5-Air-Base con pesos reorganizados, permite estudiar el efecto de reordenar expertos sin reentrenamiento sobre el rendimiento en tareas de codigo.
- Generacion de codigo en entornos de investigacion: la model card reporta ventaja frente a InfiX-V1-Base en problemas de codigo en pruebas locales, por lo que es adecuado para experimentos comparativos de generacion de codigo, no para produccion sin evaluacion propia.
- Fine-tuning posterior: al ser un modelo base con licencia MIT, puede utilizarse como punto de partida para ajuste supervisado en ingles o chino.
- Estudio de reutilizacion de codigo en infraestructura de inferencia: el proyecto compara cargadores y codigo de serving entre SGLang, StepFun y otros, lo que lo hace util como material de analisis de reproducibilidad.
- Experimentos de evaluacion de sesgo de formato: util para disenar pruebas que separen capacidad de resolucion de problemas de familiaridad con el formato del examen.

## Benchmarks y rendimiento

La model card reporta resultados comparativos agregados frente a InfiX-V1-Base, pero no publica la tabla completa de benchmarks individuales en la informacion disponible.

| Metrica | Zero-Dollar-V1-Base | InfiX-V1-Base |
|---|---|---|
| Problemas de codigo resueltos (pruebas locales del autor) | 37 mas que InfiX | referencia |
| 12 benchmarks seleccionados tras la evaluacion | -1,74 puntos | referencia |
| 23 benchmarks completos | -5,79 puntos | referencia |
| Coste de entrenamiento adicional | 0 dolares | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan 422,16 GB, por lo que se requiere al menos ese volumen de memoria, distribuido entre varias GPU.
- GPU recomendadas: no disponible en la informacion proporcionada; por volumen de pesos, el despliegue en BF16 exige configuraciones multi-GPU de clase H100/A100 con memoria agregada superior a 422 GB.
- Cabe en GPU de consumo: no en BF16. No se publican cuantizaciones GGUF ni versiones reducidas en la informacion disponible.
- Opciones de despliegue: SGLang (etiqueta declarada en los metadatos). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero-Dollar-InifX-V1-Base | 211.080.244.768 | no disponible | -1,74 pts en 12 benchmarks y -5,79 pts en 23 frente a InfiX; +37 problemas de codigo en pruebas locales | MIT | Hugging Face (245 descargas) |
| InfiX-V1-Base | 209B (segun la model card) | no disponible | referencia | no disponible | Hugging Face (InfiX-ai/InfiX-V1-base) |
| zai-org/GLM-4.5-Air-Base | no disponible | no disponible | modelo base del que deriva | no disponible | Hugging Face |
| DeepSeek-V4-Flash-Base | no disponible | no disponible | citado como comparable por InfiX | no disponible | Hugging Face |
| Xiaomi MiMo-V2.5-Base | no disponible | no disponible | citado como comparable por InfiX | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones documentado; no debe esperarse un comportamiento de asistente conversacional sin fine-tuning previo.
- Los resultados comparativos proceden de pruebas locales del autor y de benchmarks seleccionados tras la evaluacion, lo que introduce riesgo de sesgo de seleccion; la propia model card reconoce esta cuestion.
- Solo se declaran ingles y chino como idiomas soportados.
- El modelo requiere codigo personalizado (`custom_code`) segun los metadatos; la model card senala que la primera version de Transformers no pudo cargar los pesos de InfiX, por lo que conviene verificar la carga de este checkpoint antes de desplegarlo.
- El volumen de pesos (422,16 GB en BF16) impide su uso en hardware de consumo y complica el despliegue en produccion.
- La licencia MIT permite uso comercial, pero el modelo deriva de zai-org/GLM-4.5-Air-Base, cuyas condiciones de licencia no se detallan en la informacion disponible; conviene revisarlas antes de un uso comercial.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- El proyecto tiene un caracter experimental y forense (analisis de procedencia de InfiX-V1-Base); no hay evidencia de validacion independiente del rendimiento declarado.

## Enlaces

- Hugging Face: https://huggingface.co/modelcracker/Zero-Dollar-InifX-V1-Base
- Sitio de investigacion: https://modelcracker.github.io/Zero-Dollar-V1-Base/
- Informe en PDF: https://modelcracker.github.io/Zero-Dollar-V1-Base/InfiX-V1-Base-Copied-Botched-Disguised.pdf
- Repositorio GitHub: https://github.com/modelcracker/Zero-Dollar-V1-Base
- README en chino: https://huggingface.co/modelcracker/Zero-Dollar-V1-Base/blob/main/README.zh-CN.md
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air-Base
- InfiX-V1-Base: https://huggingface.co/InfiX-ai/InfiX-V1-base
- Anuncio de InfiX: https://infix.io/news/infix-v1-launch
- Codigo de Step-3.5 en SGLang: https://github.com/sgl-project/sglang/blob/e96e96757018ce842d570781ec8312f8c470493b/python/sglang/srt/models/step3p5.py#L912-L929
- Tokenizador de DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base/blob/8855555deef230a27a21a8d6f294b7b7497759b6/tokenizer.json
