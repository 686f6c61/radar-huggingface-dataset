# MudraForge/law2code-NeuSym-MuStage

## Resumen

`MudraForge/law2code-NeuSym-MuStage` es un modelo de etiquetado de tokens (token-classification) en formato ONNX desarrollado por MudraForge, pensado para una tarea muy concreta: percibir la estructura de prosa estatutaria en inglés y alimentar un pipeline neuro-simbólico que la compila en código ejecutable sobre USVM (Universal Statutory Virtual Machine). Los artefactos distribuidos son checkpoints destilados de 22-33 millones de parámetros (MiniLM-L6/L12-H384) obtenidos a partir de un ModernBERT-base de 149 millones de parámetros, con cuantización INT8, orientados a inferencia en CPU o en navegador.

Su relevancia no está en ser un modelo generativo, sino en el enfoque: a diferencia de la destilación clásica de LLM (donde un decodificador autorregresivo imita texto libre y puede alucinar cifras o cláusulas), aquí se destilan representaciones bidireccionales hacia cabezas de clasificación de conjunto cerrado y de *span* biafín. El modelo no puede generar ni inventar texto: solo emite etiquetas deterministas y límites de carácter sobre el estatuto exacto de entrada. Está inspirado en Catala para la formalización del derecho con lógica por defecto y precedencia de excepciones, aunque automatiza la traducción desde la prosa sin emplear LLM generativos.

El repositorio contiene únicamente artefactos de modelo (`weights/*.onnx`, `weights/vocab.txt`, `models_manifest.json` y el documento de protocolo de inferencia), con un tamaño total aproximado de 0,2 GB. La mayor parte del trabajo estructural reside en el post-procesador determinista del pipeline (`DeferredSpanPool` e invariantes de estructura oracional), no en los pesos neuronales aislados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional tipo Transformer (MiniLM-L6/L12-H384, destilado de ModernBERT-base de 149M) con cabezas de token-classification de conjunto cerrado y de span biafín |
| Parametros totales | 22-33 millones (MiniLM-L6/L12-H384); profesor: 149 millones (ModernBERT-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (modelos ONNX de ~22-33 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`weights/*.onnx`, `weights/vocab.txt`) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional destilado mediante destilación de conocimiento por representaciones (`arxiv:1503.02531`): el profesor es un ModernBERT-base de 149 millones de parámetros y el estudiante es un MiniLM-L6 o L12 de 384 dimensiones ocultas (22-33 millones de parámetros). Las salidas del estudiante son cabezas de clasificación de conjunto cerrado y de predicción de spans mediante atención biafín (`arxiv:1611.01734`), que producen etiquetas y límites de carácter, no texto.

La model card menciona versiones previas en PyTorch (`stage1_micro_*.pt`) basadas en Proto-CBM, aunque el texto se corta en ese punto. El pipeline de entrenamiento y destilación se describe como un sistema neuro-simbólico sin regex y sin LLM generativos, que respeta la inspiración de Catala (`arxiv:2103.03198`) para la formalización normativa y admite la bajada de AST a Literate Catala (`.catala_en`). El modelo usa ModernBERT (`arxiv:2412.13663`) como profesor y técnicas de destilación de MiniLM (`arxiv:2002.10957`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Etiquetado de tokens y detección de spans sobre prosa estatutaria en inglés (token-classification).
- Percepción de estructura legal: identificación de secciones, precondiciones, umbrales, excepciones y obligaciones procesales para su posterior compilación en AST.
- Salidas deterministas de conjunto cerrado: emite etiquetas y límites de carácter sin generar texto libre.
- Integración con post-procesado mediante `DeferredSpanPool` para obtener AST sin pérdidas (lossless) sobre el texto exacto de entrada.
- Soporte de ejecución en CPU y en navegador vía ONNX Runtime y WebAssembly (se cita un runtime Node.js/WebAssembly sin Python ni regex).
- Bajada del AST a Catala (`.catala_en`) para su ejecución en USVM.
- No es un modelo de chat, no tiene modo de razonamiento (thinking) ni capacidades de visión o audio.
- No se describe soporte de tool calling, function calling ni uso como agente autónomo; su función es de percepción dentro de un pipeline mayor.

## Casos de uso

- Compilación de estatutos ingleses a reglas ejecutables: el modelo etiqueta y delimita spans de precondiciones, umbrales y excepciones, que el post-procesador `DeferredSpanPool` convierte en un AST USVM 4.0.0 ejecutable. Es adecuado porque no puede inventar cláusulas al estar restringido a etiquetas sobre el texto exacto de entrada.
- Verificación determinista de elegibilidad y desembolsos: en un flujo donde un agente consulta si una sección aplica, el AST generado permite evaluar `isAuthorizedToDisburse: false` de forma reproducible, algo que un chatbot legal generativo no puede garantizar.
- Auditoría con trazabilidad criptográfica: cada ejecución conserva `raw.txt` y su `sourceSha256`, de modo que las etiquetas y spans producidos pueden contrastarse contra la prueba textual original. Útil para revisiones regulatorias internas.
- Extracción de referencias externas entre leyes: el pipeline marca citaciones fuera de sección como `unresolvedExternals[]`, y los `XREF` del archivo OKF las enlazan con otros estatutos o AST, lo que facilita construir grafos normativos.
- Procesamiento de políticas empresariales en inglés con estructura similar a la estatutaria (por ejemplo, políticas de compras o de aprobaciones): la model card indica que puede funcionar en estas, aunque su rendimiento en prosa no estatutaria no está garantizado.
- Ejecución en entornos sin GPU: los checkpoints ONNX INT8 de 22-33 MB pueden correr en navegador o en Node.js vía WebAssembly, lo que permite validar normativa en herramientas cliente sin servidor ni API externa.
- Investigación y benchmarking de percepción estructural: el repositorio se presenta como hub de artefactos para inspeccionar y comparar los checkpoints destilados detrás del studio interactivo, útil para estudiar alternativas a la destilación de LLM en dominios de reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: los checkpoints son ONNX INT8 de 22-33 MB; caben en memoria de cualquier CPU moderna y en GPUs muy modestas, con huella de memoria del orden de decenas de megabytes.
- GPUs recomendadas: no se requieren GPU. La model card describe el runtime como Node.js y WebAssembly, orientado a CPU y navegador.
- Caben en consumer GPU sin problema, y también en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o WebAssembly); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de token-classification.
- Latencia y throughput: no disponibles.
- Nota importante: el modelo necesita el post-procesador `DeferredSpanPool` (parte del pipeline) para producir un AST limpio; los checkpoints aislados no ofrecen spans de calidad sin ese procesamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Proposito | Licencia |
|---|---|---|---|---|
| `law2code-NeuSym-MuStage` | Encoder destilado (MiniLM-L6/L12) sobre ONNX INT8 | 22-33M | Token-classification estructural legal + pipeline USVM | Apache-2.0 |
| ModernBERT-base (profesor) | Encoder Transformer | 149M | Modelo base generalista multilingue/ingles | Apache-2.0 |
| MiniLM-L6-H384 | Encoder destilado | ~22M | Sentence embeddings / clasificacion general | Apache-2.0 |
| Modelos legales generativos tipo chatbot | Decodificadores autoregresivos | variable | Respuestas en texto legal | variable |

No se dispone de modelos comparables de la misma categoría (compilacion neuro-simbolica de estatuto a codigo) para contrastar en la informacion proporcionada. Frente a un chatbot legal generativo, la diferencia clave es que este modelo es de clasificacion determinista y no genera texto, con lo que elimina el riesgo de alucinacion de cifras y clausulas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero la cobertura se limita a prosa estatutaria en inglés; probablemente hereda sesgos de la normativa de entrenamiento.
- Riesgo de alucinación: bajo por diseño (salidas de conjunto cerrado sin generación), pero la calidad final depende del pipeline de post-procesado; sin `DeferredSpanPool`, las predicciones pueden aparecer como spans rotos.
- Limitaciones de idioma y dominio: solo inglés y orientado a `raw bare-act prose`; el rendimiento en prosa no estatutaria no está garantizado y está en desarrollo activo.
- Restricción de alcance: no es un modelo de propósito general (NER, chatbot legal ni calculadora fiscal autónoma). No sirve para tareas fuera de la percepción estructural del estatuto.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial. Sin embargo, los componentes asociados (`@mudraforge/statutory`, runtime Node.js/WebAssembly) no se distribuyen en este repositorio y sus condiciones no se detallan.
- Caveat de producción: el modelo se actualiza en `main` con cadencia regular y desarrollo interno adelantado a las sincronizaciones públicas; conviene fijar tags de Git para reproducibilidad.
- No se indica si la precisión de extracción está cuantificada y, sin benchmarks publicados, la evaluación en producción debe hacerse de forma particular.
- El identificador de pipeline es `token-classification` y no se publica la longitud máxima de contexto; conviene verificar en pruebas con documentos estatutarios largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MudraForge/law2code-NeuSym-MuStage
- Studio interactivo: https://huggingface.co/spaces/yamero999/law2code
- Documento de protocolo: `MUDRAFORGE_STANDARD_OF_INFERENCE.md` (en el repositorio)
- Manifiesto de checksums y tensores: `models_manifest.json` (en el repositorio)
- Repositorio del runtime (pendiente de publicación): `MudraForge/neusym-law2code`
- Paquete de runtime USVM y OKF: `@mudraforge/statutory`
- Paper Catala: https://arxiv.org/abs/2103.03198
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper MiniLM: https://arxiv.org/abs/2002.10957
- Paper de destilación de conocimiento: https://arxiv.org/abs/1503.02531
- Paper de atención biafín para span extraction: https://arxiv.org/abs/1611.01734
