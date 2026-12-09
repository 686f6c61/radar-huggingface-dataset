# KRAFTON/Raon-1-mini-gguf

## Resumen

Raon-1 mini es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 28.800 millones de parámetros totales y 4.300 millones activos por token, desarrollado y entrenado desde cero por KRAFTON AI. Está disenado especificamente para destacar en conversacion en coreano y en tareas agenticas, y forma parte de la familia abierta de modelos Raon publicada bajo licencia Apache 2.0. El repositorio resenado aqui, KRAFTON/Raon-1-mini-gguf, contiene las conversiones a formato GGUF del checkpoint original en BF16 para su uso con llama.cpp.

La arquitectura es un MoE hibrido con 25 capas, de las cuales 18 son capas de atencion lineal Raon Delta Attention (RDA) y 7 son capas de atencion completa con Gated MLA. Esta disposicion reduce drasticamente el coste de la cache KV: solo las 7 capas MLA mantienen cache, con aproximadamente 8 KiB por token en BF16. El modelo soporta de forma nativa hasta 262.144 tokens de contexto y utiliza codificacion posicional NoPE.

Su relevancia actual radica en tres factores: un modo de razonamiento configurable con seis niveles de esfuerzo, soporte de tool calling orientado a flujos agenticos, y eficiencia de memoria que permite, en el formato NVFP4 del modelo base, inferencia con la ventana completa de 256K en 20 GiB de VRAM. La version GGUF anade ademas un modelo draft DFlash2 para decodificacion especulativa acelerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (18 capas Raon Delta Attention + 7 capas Gated MLA) |
| Parametros totales | 28.783.231.402 (28,8B) |
| Parametros activos | 4,3B por token (6 de 128 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | GGUF (Q6_K y menores cuantizados con imatrix); el modelo base ofrece MXFP8 y NVFP4 |
| Idiomas soportados | Coreano, ingles, japones, chino, espanol, frances y tailandes |
| Licencia | Apache 2.0 (acceso bajo solicitud mediante gating) |
| Formato de pesos | GGUF (llama.cpp); pesos originales en BF16 con expertos enrutados en MXFP8 |

## Arquitectura y entrenamiento

Raon-1 mini emplea un transformer MoE hibrido de 25 capas con tamano oculto 2.560, 40 cabezas de atencion y 128 expertos enrutados de tamano intermedio 1.088. De las 25 capas, 18 usan Raon Delta Attention (RDA), una variante que desacopla las puertas de borrado y escritura de Kimi Delta Attention y que, segun el autor, mejora el rendimiento en contexto largo respecto a KDA. Las 7 capas restantes usan Gated MLA con rango LoRA de 576 para query y 512 para KV, con dimension de cabeza 192 para QK y 128 para V. La codificacion posicional es NoPE. Ademas, el modelo incorpora Raon-mHC, una optimizacion de las hyper-connections con restriccion de variedad (mHC) de DeepSeek que reduce coste computacional y acelera el entrenamiento.

El modelo fue entrenado desde cero por KRAFTON AI sobre un corpus multilingue que cubre coreano, ingles, japones, chino, espanol, frances y tailandes. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Entre las innovaciones tecnicas destacadas estan el modo de razonamiento integrado con seis niveles de esfuerzo seleccionables por peticion, el soporte de decodificacion especulativa mediante el draft model DFlash2, y el diseno de atencion hibrida que limita la cache KV a las capas MLA.

## Capacidades

- Generacion de texto y razonamiento con modo thinking integrado y seis niveles de esfuerzo de razonamiento (`none`, `low`, `medium`, `high`, `xhigh`, `max`) configurables por peticion.
- Razonamiento matematico y cientifico de alto nivel, con resultados destacados en AIME 2026, HMMT Feb 2026 y GPQA Diamond.
- Conversacion multi-turno con gestion de contexto largo, lider en los benchmarks MultiChallenge y BrowseComp Plus entre los MoE comparados.
- Tool calling y function calling para flujos agenticos, con soporte declarado para Hermes Agent, Pi y OpenCode.
- Ejecucion agentica multi-paso, incluyendo tareas de ingenieria de software verificadas (SWE-Verified) y tareas de tipo GDPVal.
- Capacidades multilingues con especial solidez en coreano y buen rendimiento en ingles, ademas de japones, chino, espanol, frances y tailandes.
- Decodificacion especulativa acelerada mediante el modelo draft DFlash2.
- Eficiencia de memoria en los formatos del modelo base (MXFP8 y NVFP4), con soporte de contexto completo en 20 GiB de VRAM en NVFP4.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno extensas con hasta 262.144 tokens de contexto y un rendimiento destacado en MultiChallenge, lo que lo hace adecuado para soporte conversacional prolongado en el mercado coreano.
- Asistentes agenticos con tool calling: integrado en frameworks como Hermes Agent u OpenCode, puede orquestar llamadas a herramientas y APIs en flujos de varios pasos, aprovechando el modo de razonamiento configurable para ajustar coste y latencia.
- Automatizacion de tareas de ingenieria de software: con resultados en SWE-Verified, puede emplearse en pipelines de resolucion de issues, generacion de parches y revision asistida de codigo dentro de entornos de CI/CD.
- Investigacion matematica y cientifica asistida: los niveles de razonamiento `high`, `xhigh` y `max` permiten abordar problemas de competicion y cuestiones de nivel posgrado en fisica y quimica (GPQA Diamond) con mayor profundidad de cadena de pensamiento.
- Busqueda aumentada y sintesis de informacion: su rendimiento en BrowseComp Plus lo hace util para agentes de navegacion y recuperacion que deben sintetizar informacion de multiples fuentes en contexto largo.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF Q6_K e inferiores, generadas con imatrix, permiten ejecutar el modelo con llama.cpp en estaciones de trabajo y GPUs de gama alta para uso personal o prototipado.
- Procesamiento de documentos largos multilingues: la ventana de 256K tokens y el soporte de siete idiomas permiten resumir, extraer y clasificar documentacion extensa en espanol, frances o coreano sin fragmentacion.

## Benchmarks y rendimiento

| Benchmark | Raon-1 mini |
|---|---|
| AIME 2026 | 96,7 |
| HMMT Feb 2026 | 87,1 |
| GPQA Diamond | 86,0 |
| MultiChallenge | 64,9 |
| BrowseComp Plus | 55,9 |

La model card compara estos resultados con Qwen3.6 35B-A3B, Gemma 4 26B-A4B, Flint (40B-A2.5B) e Inkling 2 Mini en los benchmarks AA-Omniscience, GPQA Diamond, IFBench, MultiChallenge, BrowseComp Plus, SWE-Verified, GDPVal y un benchmark interno de conversacion en coreano (Chatbot Korean). Los valores numericos de esos modelos comparados no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo base en NVFP4 permite inferencia con contexto completo de 256K en 20 GiB de VRAM. En GGUF, el tamano del repositorio (266,6 GB) incluye todas las cuantizaciones; una cuantizacion Q6_K de un modelo de 28,8B se situa aproximadamente en el rango de 22-24 GB, y las cuantizaciones Q4 o inferiores en torno a 16-18 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: para el contexto completo en precision alta, GPUs de datacenter como A100 80 GB o H100; para cuantizaciones GGUF bajas, GPUs de consumo de gama alta con 24 GB (RTX 4090, RTX 3090) pueden ser suficientes para contextos moderados.
- Cabe en GPU de consumo: si, en cuantizaciones Q4/Q5/Q6 con llama.cpp, con la salvedad de que el contexto largo incrementa la memoria necesaria por la cache KV de las capas MLA (unos 8 KiB por token en BF16).
- Opciones de despliegue: llama.cpp de forma nativa (formato GGUF), y en el modelo base vLLM u otros motores compatibles con MXFP8/NVFP4. El repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con el draft DFlash2 esta pensada para reducir la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Raon-1 mini | 28,8B | 4,3B | 262.144 | Apache 2.0 | MoE hibrido RDA/MLA, foco en coreano y agentes |
| Qwen3.6 35B-A3B | 35B | 3B | no disponible | no disponible | Comparado en la model card; valores no disponibles |
| Gemma 4 26B-A4B | 26B | 4B | no disponible | no disponible | Comparado en la model card; valores no disponibles |
| Flint | 40B | 2,5B | no disponible | no disponible | Comparado en la model card; valores no disponibles |
| Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible | Comparado en la model card; valores no disponibles |

Los datos de rendimiento comparado de estos modelos no se detallan numericamente en la informacion proporcionada; solo se indica que Raon-1 mini lidera en MultiChallenge y BrowseComp Plus dentro de ese grupo.

## Limitaciones y advertencias

- El acceso al modelo esta sujeto a gating: es necesario solicitar permiso en Hugging Face indicando nombre, afiliacion, puesto, pais y uso previsto, aunque la licencia sea Apache 2.0.
- El entrenamiento esta especialmente orientado al coreano; el rendimiento en espanol, frances, japones, chino y tailandes es secundario y no se documentan evaluaciones especificas por idioma.
- No se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO, lo que limita la evaluacion de sesgos y del riesgo de alucinacion.
- Los benchmarks presentados son en su mayoria de razonamiento y agenticos; no se aportan datos de seguridad, toxicidad ni robustez frente a prompts adversarios.
- El contexto nativo de 262.144 tokens implica un coste de cache KV de aproximadamente 8 KiB por token en BF16 en las capas MLA, lo que puede agotar la VRAM en configuraciones de consumo con contextos muy largos.
- Las cuantizaciones GGUF Q6_K e inferiores se generaron con imatrix; no se documenta la perdida de calidad respecto al BF16 original.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del gating y las politicas de KRAFTON AI para despliegues en produccion.
- El modelo base almacena los expertos enrutados en MXFP8, un formato que puede requerir hardware especifico (Blackwell o superior) para aprovechar NVFP4.

## Enlaces

- Repositorio GGUF: https://huggingface.co/KRAFTON/Raon-1-mini-gguf
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Modelo draft DFlash2: https://huggingface.co/KRAFTON/Raon-1-mini-dflash2
- Playground: https://raon-console.krafton.ai/playground/guest
- Pagina de KRAFTON AI: https://krafton.ai/en/
- Perfil de KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- X de KRAFTON AI: https://x.com/Krafton_AI
- Discord de la comunidad: https://discord.gg/sDG7mmZPnc
