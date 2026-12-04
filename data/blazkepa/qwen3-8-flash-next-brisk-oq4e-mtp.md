# blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP

## Resumen

Qwen3.8-Flash-Next-Brisk-oQ4e-MTP es un ajuste fino (LoRA fusionado) del modelo Qwen3.8-Flash-Next-norev-oQ4e-MTP, publicado por el usuario blazkepa. El modelo base es una variante cuantizada a 4 bits (esquema oQ4e) del Qwen3.8-Flash-Next de Alibaba, una arquitectura MoE de aproximadamente 180 000 millones de parametros totales. El objetivo de este ajuste es concreto: ensenar al modelo a dejar de razonar una vez que ya ha verificado su respuesta, reduciendo el numero de generaciones que agotan el limite de tokens sin aportar nada nuevo.

El autor detecto que, con el modo de razonamiento activado, el modelo base seguia divagando mucho despues de haber alcanzado una solucion valida: en su benchmark de codigo, 28 de cada 100 respuestas con razonamiento terminaban chocando contra el limite de 32 000 tokens. Para corregirlo, muestreo las propias trazas de razonamiento del modelo sobre 210 problemas de entrenamiento, identifico el punto en el que la respuesta ya superaba los tests y ajusto un LoRA (rango 16, 8 bits) sobre sus propias trazas truncadas en ese punto. No se introdujo conocimiento nuevo ni se usaron salidas de otros modelos.

El resultado es un modelo pensado para ejecutarse en Apple Silicon mediante oMLX, con decodificacion especulativa MTP (multi-token prediction) integrada, que ocupa 108 GB en disco tras la actualizacion de diciembre de 2026 (que devuelve los expertos enrutados a 4 bits). La licencia es la qwen-community-1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion, Gated DeltaNet y expertos compartidos; cabecera MTP para decodificacion especulativa |
| Parametros totales | 179 999 981 459 (aproximadamente 180 000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona mediciones a 19 000 tokens de contexto, pero no se especifica la ventana maxima) |
| Tipos de cuantizacion | oQ4e (4 bits) en pesos base; LoRA en 8 bits; `down_proj` de expertos enrutados a 4 bits desde diciembre de 2026 (antes 6 bits) |
| Idiomas soportados | en (ingles); el autor menciona datos de calibracion en polaco y algo de chino, japones y coreano, pero la model card solo declara ingles |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-Flash-Next: un transformer con mezcla de expertos que combina capas de atencion con Gated DeltaNet y proyecciones de expertos compartidos. Sobre esta base, el autor aplica un LoRA de rango 16 sobre las proyecciones de atencion, Gated DeltaNet y expertos compartidos (300 tensores, todos en 8 bits), que se fusiona en los pesos cuantizados existentes. Ademas, la version de diciembre re-cuantiza el `down_proj` de los expertos enrutados de 6 a 4 bits en las 48 capas y en la cabecera MTP, utilizando GPTQ sobre la propia rejilla de cuantizacion del modelo base (GBP-DE) para preservar la edicion "norev" que elimina el exceso de auto-discusion.

El entrenamiento del LoRA es un ajuste supervisado sobre las propias trazas de razonamiento del modelo base (norev), muestreadas en 210 problemas de codigo. Para cada problema se identifico el punto en el que la respuesta generada ya pasaba los tests y se entreno al modelo para que terminara el razonamiento en ese punto. No se emplearon datos de otros modelos ni se anadio conocimiento nuevo. La calibracion de GPTQ para la re-cuantizacion uso aproximadamente 110 000 tokens de codigo, razonamiento, llamadas a herramientas, texto en ingles y polaco y algo de chino, japones y coreano, con 12 000 tokens reservados para validacion. La innovacion principal es la combinacion de decodificacion especulativa MTP (con una tasa de aceptacion del 89 % en el benchmark del autor) y este ajuste de "parada temprana" del razonamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento (thinking) activado por defecto.
- Generacion de codigo: el autor lo evalua con un benchmark de codigo propio y reporta mejoras en la tasa de exito al limitar el razonamiento excesivo.
- Razonamiento con presupuesto de tokens: el modelo puede configurarse con un limite de tokens de pensamiento (por ejemplo, 28 000 tokens) y se adapta para responder antes de agotarlo.
- Soporte de llamadas a herramientas (tool calling / function calling), segun los datos de calibracion del autor que incluyen trazas de llamadas a herramientas.
- Capacidades multilingues limitadas: declarado en ingles; el autor menciona calibracion con texto en polaco y algo de chino, japones y coreano, pero no se garantiza un rendimiento multilingue amplio.
- Decodificacion especulativa MTP integrada, que acelera la generacion en hardware Apple Silicon.
- Capacidad de vision: la model card menciona que la torre de vision no se ha tocado, lo que sugiere que el modelo base podria incluir capacidades de vision, aunque no se detalla su funcionamiento en esta variante.

## Casos de uso

- Generacion de codigo en produccion con razonamiento controlado: el modelo puede integrarse en pipelines de CI/CD o asistentes de programacion donde se necesita que el modelo razone lo suficiente para resolver el problema pero sin agotar el presupuesto de tokens; el ajuste "Brisk" reduce las respuestas que chocan contra el limite de 32 000 tokens.
- Asistentes de codigo en local sobre Apple Silicon: al ejecutarse con oMLX en un Mac con 128 GB de RAM, permite desplegar un modelo de 180 000 millones de parametros en hardware de consumo, con una velocidad de aproximadamente 111 tokens por segundo en un benchmark corto.
- Razonamiento con presupuesto de tokens definido: en aplicaciones donde el coste por token es critico, se puede fijar un limite de pensamiento (por ejemplo, 28 000 tokens) y el modelo tiende a responder antes de agotarlo, con una tasa de exito razonable segun el autor.
- Automatizacion de tareas de analisis y resolucion de problemas: el modo de razonamiento permite abordar problemas de logica, matematicas o analisis de datos, con la ventaja de que el modelo deja de divagar una vez verificada la respuesta.
- Experimentacion e investigacion en tecnicas de parada temprana del razonamiento: el repositorio de GitHub del autor incluye el codigo de muestreo, seleccion de puntos de parada, entrenamiento y fusion del LoRA, lo que lo hace util para investigadores que quieran replicar o extender la tecnica.
- Despliegue de agentes conversacionales multi-turno en ingles: el modelo soporta llamadas a herramientas y razonamiento multi-paso, adecuado para agentes que necesitan decidir cuando han terminado una tarea.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark propio del autor sobre codigo (100 problemas), no de benchmarks estandar como MMLU o HumanEval.

| Metrica | norev (base) | Brisk noviembre | Brisk diciembre |
|---|---|---|---|
| Exito con razonamiento (xhigh) | 69 | 75 y 78 (dos ejecuciones) | mismo que noviembre |
| Respuestas que agotan 32 k tokens | 28 de 100 | 20 y 17 | no disponible |
| Exito sin razonamiento | no disponible | ligeramente inferior (respuestas mas largas) | no disponible |
| Tasa de aceptacion MTP | no disponible | 84-89 % | 89 % |
| Velocidad (tok/s, benchmark corto) | no disponible | 106-110 (oMLX antiguo) | 111 (oMLX 0.8.5.dev1) |
| Velocidad a 19 k de contexto | no disponible | 88 tok/s | no re-medido |

El autor indica que el conocimiento general y el polaco no se ven afectados por el ajuste. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 86 GB en memoria en un Mac de 128 GB para la version de noviembre; la version de diciembre deberia ocupar unos 10 GB menos en memoria (el autor no obtuvo una cifra limpia en memoria para esta version). En disco ocupa 108 GB.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (probado en MacBook Pro M5 Max de 128 GB con macOS 26). No se mencionan GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con 128 GB de memoria unificada; no se ha probado en GPU NVIDIA de consumo.
- Opciones de despliegue: oMLX (version 0.8.5.dev1 para esta version), con soporte de decodificacion especulativa MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 111 tokens por segundo en un benchmark corto de codigo; 88 tokens por segundo a 19 000 tokens de contexto (medido en la version de noviembre). La tasa de aceptacion del borrador MTP es del 89 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Brisk-oQ4e-MTP | ~180 000 M (MoE) | no disponible | qwen-community-1.0 | Hugging Face, MLX | Ajuste LoRA para parada temprana del razonamiento; 108 GB en disco |
| Qwen3.8-Flash-Next-norev-oQ4e-MTP | ~180 000 M (MoE) | no disponible | qwen-community-1.0 | Hugging Face, MLX | Modelo base sin el ajuste Brisk; 118 GB en disco (expertos a 6 bits) |
| Qwen3.8-Flash-Next (original) | ~180 000 M (MoE) | no disponible | qwen-community-1.0 | Hugging Face | Modelo base de Alibaba; sin cuantizacion oQ4e ni edicion norev |

No se dispone de datos de benchmarks estandar para comparar con modelos de otros fabricantes. La comparativa se limita a las variantes del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un ajuste sobre un modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no se cuantifica; el ajuste no anade conocimiento nuevo, solo modifica el comportamiento de parada del razonamiento, por lo que el riesgo de alucinacion es el del modelo base.
- Limitaciones de contexto o idioma: la model card solo declara ingles; el autor menciona calibracion con polaco y algo de chino, japones y coreano, pero no se garantiza un rendimiento multilingue. La longitud maxima de contexto no se especifica.
- Restricciones de licencia: la licencia qwen-community-1.0 puede imponer condiciones al uso comercial; es necesario revisar el texto completo de la licencia antes de usarlo en produccion.
- Caveat importante: el modelo esta pensado para usarse con el modo de pensamiento activado; sin el, las respuestas se alargan y el rendimiento puede degradarse. El autor recomienda configurar 64 000 tokens de salida en lugar de los 32 000 por defecto de oMLX, ya que aproximadamente la mitad o mas de las respuestas que agotan el limite pasan cuando tienen espacio para terminar.
- El modelo solo se ha probado en Apple Silicon con oMLX; no hay garantias de funcionamiento en otras plataformas o frameworks.
- La cuantizacion a 4 bits puede introducir perdida de calidad en comparacion con el modelo en precision completa; el autor reporta que el conocimiento general y el polaco no se ven afectados, pero no se han publicado evaluaciones exhaustivas.
- El benchmark utilizado es propio del autor (100 problemas de codigo), no un benchmark estandar, lo que limita la comparabilidad con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP
- Modelo base norev: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-norev-oQ4e-MTP
- Repositorio de codigo y resultados: https://github.com/blazkepa/flash-next-norev
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- oMLX (herramienta de despliegue): https://github.com/jundot/omlx
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
- Paper de MoEQuant (Hu et al., 2025): https://arxiv.org/abs/2505.03804
