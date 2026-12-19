# agbalu/Jugurtha-4B-MLX-4bit

## Resumen

Jugurtha-4B-MLX-4bit es la version cuantizada a 4 bits en formato MLX de Jugurtha-4B, presentado por su autor (agbalu) como el primer modelo fundacional para cabilio (taqbaylit, codigo `kab`, escritura latina) con razonamiento nativo en cadena de pensamiento. El modelo base es un causal LM de tipo transformer con arquitectura Qwen3.5 (segun los tags del repositorio) y aproximadamente 4.000 millones de parametros, disenado para generar texto en cabilio, ingles y frances.

Su relevancia radica en dos factores: cubre una lengua minoritaria con muy pocos recursos digitales y lo hace con un formato optimizado de forma nativa para Apple Silicon mediante MLX, lo que permite ejecutarlo en Macs con memoria unificada (el autor indica unos 2,5 GB de RAM). Ademas, incorpora un modo de razonamiento dual (con y sin etiquetas think) que se activa desde la plantilla de chat.

La ficha se centra en la variante MLX de 4 bits; los pesos safetensors completos, las evaluaciones detalladas y los datos de entrenamiento se remiten al repositorio principal `agbalu/Jugurtha-4B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3.5 segun tags), con modo de razonamiento nativo |
| Parametros totales | Aproximadamente 4B (indicado en el nombre; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); pesos base en safetensors en el repo principal |
| Idiomas soportados | Cabilio (kab), ingles (en), frances (fr) |
| Licencia | AƔBALU Community Model License 1.0 (uso no comercial gratuito; comercial con acuerdo de pago) |
| Formato de pesos | MLX (safetensors) |
| Tamano del repositorio | 2,4 GB |
| Libreria | mlx / mlx-lm |
| Modelo base | agbalu/Jugurtha-4B |

## Arquitectura y entrenamiento

El modelo es un causal LM de arquitectura transformer, etiquetado como `qwen3_5` en los tags del repositorio, lo que sugiere una arquitectura derivada o compatible con la familia Qwen3.5. La variante publicada aqui es una cuantizacion a 4 bits en formato MLX, pensada para ejecucion en Apple Silicon (M1, M2, M3, M4) mediante el framework MLX de Apple. El modelo soporta un esquema de razonamiento dual: si la generacion del asistente comienza con la etiqueta de apertura think, el modelo articula su cadena de pensamiento en taqbaylit antes de la respuesta final; si se abre y cierra la etiqueta think de forma vacia, responde de manera directa.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas mas alla del modo de razonamiento y la cuantizacion MLX. El autor remite a la model card del repositorio principal `agbalu/Jugurtha-4B` para los detalles completos de entrenamiento.

## Capacidades

- Generacion de texto en cabilio (taqbaylit), ingles y frances.
- Razonamiento en cadena de pensamiento nativo, con modo thinking activable o desactivable mediante la plantilla de chat.
- Generacion conversacional con plantilla de chat estilo ChatML (`<|im_start|>` / `<|im_end|>`).
- Capacidad de respuesta directa en modo sin razonamiento, apta para aplicaciones de baja latencia.
- Soporte de inferencia local en Apple Silicon mediante `mlx-lm` (API de Python, CLI y servidor local).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Aplicaciones de traduccion y asistencia linguistica para cabilio: el modelo puede traducir y redactar en taqbaylit, una lengua con escasos modelos disponibles, lo que lo hace adecuado para herramientas de preservacion linguistica y educacion.
- Chat local en Mac: mediante `mlx_lm.server` se puede desplegar un servidor conversacional local con unos 2,5 GB de RAM, util para prototipado y demos sin GPU dedicada.
- Educacion e investigacion sobre lenguas amaziges: sirve como base para experimentos de NLP en bereber, ajuste fino y evaluacion de tecnicas de razonamiento en lenguas de bajos recursos.
- Generacion de contenido divulgativo en cabilio: articulos, resumenes y materiales comunitarios con el modo thinking activado para tareas que requieren explicaciones paso a paso.
- Asistencia bilingue cabilio-frances o cabilio-ingles: atencion a usuarios que mezclan idiomas en contextos administrativos o educativos en Argelia y la diaspora.
- Prototipos de razonamiento verificable: el modo thinking permite inspeccionar la cadena de razonamiento en taqbaylit antes de la respuesta, util en investigacion sobre interpretabilidad y evaluacion de modelos en lenguas minoritarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las evaluaciones del repositorio principal (FLORES+, KabBench, IFEval, GSM8K), pero no incluye cifras en esta variante cuantizada.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,5 GB de memoria unificada en Apple Silicon, segun el autor.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con MLX; no esta pensado para GPU NVIDIA en este formato.
- Cabe en equipos consumer: si, en cualquier Mac con chip de la serie M y al menos 4-8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (API de Python, CLI `mlx_lm.generate` y servidor `mlx_lm.server`). Para GPU NVIDIA o CPU habria que usar los pesos safetensors del repositorio principal con otros runtimes (no documentado en esta ficha).
- Latencia y throughput: no disponibles; el autor menciona "alto throughput" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Jugurtha-4B-MLX-4bit | ~4B | No disponible | kab, en, fr | AƔBALU Community 1.0 (no comercial) | MLX 4-bit |
| Jugurtha-4B (base) | ~4B | No disponible | kab, en, fr | AƔBALU Community 1.0 | safetensors |
| Qwen3.5 4B (familia referenciada) | ~4B | No disponible | multilingue | Apache 2.0 (segun familia Qwen) | safetensors, GGUF, MLX |
| Modelos MLX 4-bit de proposito general | variable | variable | multilingue | variable | MLX 4-bit |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La principal diferencia frente a alternativas de proposito general es el soporte nativo de cabilio y el modo de razonamiento en esa lengua; frente al modelo base, la variante MLX 4-bit reduce el consumo de memoria a costa de precision.

## Limitaciones y advertencias

- Licencia restrictiva: la AƔBALU Community Model License 1.0 permite uso personal, educativo, de investigacion y comunitario no comercial; cualquier uso empresarial, servicio de pago o salida monetizada requiere un acuerdo comercial de pago con el autor. Ademas, aplican los terminos del modelo upstream (Qwen3.5).
- Riesgo de alucinacion: al ser un modelo de ~4B y entrenado para una lengua de bajos recursos, es esperable una tasa de alucinacion relevante, especialmente en cabilio, donde los datos de entrenamiento son escasos.
- Cobertura linguistica limitada a kab, en y fr; no se documenta soporte de arabe ni de otras variantes bereberes.
- Longitud de contexto no documentada en esta ficha; conviene verificar en el repositorio principal antes de usarlo en tareas de contexto largo.
- La cuantizacion a 4 bits introduce perdida de precision frente al modelo base; no hay evaluaciones publicadas de esa degradacion.
- Formato MLX exclusivo para Apple Silicon; no es directamente ejecutable en GPU NVIDIA sin convertir o usar los pesos del repositorio principal.
- El recuento de parametros no esta verificado oficialmente (la propia plataforma lo advierte); el tamano de 4B proviene del nombre del modelo.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agbalu/Jugurtha-4B-MLX-4bit
- Modelo base: https://huggingface.co/agbalu/Jugurtha-4B
- Licencia: https://huggingface.co/agbalu/Jugurtha-4B-MLX-4bit/resolve/main/LICENSE-MODEL
- Contacto comercial: mailto:abderahmane.ainouche.ai@gmail.com
