# Gabt123/Inkling-2-Mini-Unbound-V3.1-Ninfer-V3

## Resumen

Inkling-2-Mini-Unbound V3.1 — NInfer V3 es un artefacto de inferencia empaquetado en formato nativo `.ninfer` a partir de los pesos de `nokeepai/Inkling-2-Mini-Unbound` v3.1, un fine-tune sin censura (refusal-removed) del modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario Gabt123 (GabtJe) y no constituye un modelo nuevo: la arquitectura, la plantilla de chat y el comportamiento son idénticos a los de la release de nokeepai; lo que cambia es el contenedor de pesos optimizado para el motor NInfer sobre GPUs Blackwell (SM120).

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) multimodal que acepta texto e imagen (pipeline `image-text-to-text`) e incorpora un cabezal DSpark de decodificación especulativa de 3 capas. El artefacto empaquetado pesa 18,89 GiB y conserva las codificaciones nativas de los expertos enrutados: NVFP4_MUL en las capas 0–19 y MXFP8 en las capas 20–23, sin recuantización.

Es relevante ahora porque demuestra un flujo de conversión autoservicio de un MoE multimodal cuantizado a un formato de runtime específico de hardware (NInfer v3 sobre RTX 5090 / RTX PRO 4500), con soporte de contexto largo (hasta 131.072 tokens configurados y capacidad reportada de ~275.000 tokens en la variante oficial) y decodificación especulativa integrada. Su público objetivo es la investigación local, el red-teaming y flujos agénticos controlados por el usuario, no el despliegue directo a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision) con cabezal DSpark de decodificacion especulativa (3 capas, `block_size=8`, RNN de Markov recurrente) |
| Parametros totales | no disponible (repo de 40,6 GB; artefacto de pesos de 18,89 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens configurados en el ejemplo de uso; capacidad reportada de ~275.395 tokens en la variante oficial NInfer (FP8 full KV + BF16 SWA) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4_MUL (capas 0–19) y MXFP8 (capas 20–23), importados sin recuantizacion; variantes A16Only (sin calibracion W4A4) y AllowA4 (calibracion W4A4 transferida, experimental) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada de la release de nokeepai) |
| Formato de pesos | `.ninfer` (NInfer v3); el repositorio base ofrece safetensors (~19,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidad multimodal: procesa texto e imagen mediante un procesador de imagen separado y un presupuesto de activacion de vision de aproximadamente 1 GiB por defecto. Los expertos enrutados conservan sus codificaciones nativas del checkpoint original (NVFP4_MUL en las 20 primeras capas, MXFP8 en las cuatro restantes), lo que sugiere un entrenamiento o calibracion previa orientada a precisiones bajas. El cabezal DSpark añade decodificacion especulativa con `block_size=8` y una proyeccion de unembed del RNN de Markov preplegada offline en FP64.

Sobre el entrenamiento no se proporcionan datos en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la intervencion de nokeepai: un fine-tune «Unbound» con eliminacion de rechazos (abliterated / refusal-removed) y un complemento anti-bucle denominado Prime, que modifica el comportamiento generativo sin alterar la arquitectura. La conversion a `.ninfer` la realiza Gabt123 con la receta `inkling2` de NInfer y los componentes `text,vision,dspark`, en 41,3 s sobre una RTX PRO 4500 Blackwell de 32 GiB.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo.
- Procesamiento de imagen junto a texto (image-text-to-text); la vision se activa con `--vision`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas con benchmarks en esta release.
- Decodificacion especulativa DSpark con `--spec dspark --draft-tokens 7 --proposal-head full`, que acelera la generacion autoregresiva.
- Soporte de KV cache en BF16 y FP8 tanto para atencion completa como para ventana deslizante (SWA).
- Comportamiento sin guardrails de seguridad (refusal-removed), orientado a ficcion, red-teaming y flujos agenticos controlados por el usuario.
- Complemento anti-bucle Prime de nokeepai para mitigar repeticiones degeneradas.
- Capacidades multilingues: solo ingles declarado.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y analisis de seguridad: el checkpoint conserva los pesos sin rechazos, lo que permite estudiar comportamientos adversarios, jailbreaks y respuestas a prompts maliciosos en un entorno local aislado, sin exponer el modelo a usuarios finales.
- Investigacion sobre alineacion y refusal: comparar las respuestas del modelo abliterated con las del base `thinkingmachines/Inkling-2-Mini` para analizar que circuitos o direcciones de activacion se ven afectados por la eliminacion de rechazos.
- Generacion de ficcion y narrativa larga: con hasta 131.072 tokens de contexto configurados y KV en FP8, se pueden mantener arcos narrativos extensos con coherencia entre capitulos y personajes.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o paginas escaneadas en un pipeline local sobre una RTX 5090.
- Prototipado de agentes autonomos en local: la decodificacion especulativa DSpark y el contexto largo lo hacen adecuado para bucles de razonamiento multi-paso ejecutados en una sola GPU de consumo, con control total sobre los pesos y el runtime.
- Evaluacion de infraestructura NInfer: sirve como caso de prueba para medir latencia, aceptacion especulativa y capacidad real de KV/State en hardware Blackwell (SM120) antes de adoptar el motor en produccion.
- Experimentacion con cuantizacion NVFP4/MXFP8: al preservar las codificaciones nativas de los expertos, permite estudiar el impacto de precisiones bajas en calidad y throughput sin recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que «no benchmark claim is made for this conversion» y solo documenta una prueba de humo (smoke test) del CLI de NInfer: carga de 18,3 GiB de pesos, generacion correcta y aceptacion de DSpark en un prompt corto.

| Metrica | Valor |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Tiempo de conversion | 41,3 s (RTX PRO 4500 Blackwell, 32 GiB) |
| Aceptacion DSpark | reportada en prompt corto, sin cifra |
| Capacidad de contexto medida | ~275.395 tokens (variante oficial NInfer, misma arquitectura y receta KV) |

## Requisitos de hardware

- VRAM para inferencia: el artefacto carga 18,3 GiB de pesos; con KV en FP8 y vision activa se recomienda al menos 32 GiB. La variante oficial reporta una ejecucion de contexto largo en una unica RTX 5090 de 32 GiB.
- GPUs soportadas: SM120 (Blackwell), es decir, RTX 5090 y RTX PRO 4500; el runtime requiere CUDA 13.
- GPU de consumo: si, cabe en una RTX 5090 (32 GiB). No se documenta soporte para GPUs Ampere o Ada (A100, H100, RTX 4090) con este artefacto `.ninfer`.
- Despliegue: exclusivamente mediante NInfer (`ninfer-serve`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato. Para esos motores habria que usar los safetensors originales de `nokeepai/Inkling-2-Mini-Unbound`.
- Presupuesto de memoria: la vision consume aproximadamente 1 GiB adicional por defecto, reduciendo el espacio para KV/State; `--swa-kv-dtype fp8` reduce a la mitad el footprint de la ventana deslizante.
- Latencia y throughput: no disponibles; solo se confirma que la decodificacion especulativa DSpark funciona y que la variante A16Only puede ser mas lenta que el artefacto calibrado AllowA4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Gabt123/Inkling-2-Mini-Unbound-V3.1-Ninfer-V3 | no disponible | 131.072 config. / ~275.000 medido | `.ninfer` / NInfer, SM120 | Apache-2.0 | Conversion autoservicio, A16Only sin calibracion W4A4 |
| neroued/Inkling-2-Mini-NInfer | no disponible | ~275.395 | `.ninfer` / NInfer | Apache-2.0 | Artefacto oficial con calibracion W4A4 (AllowA4), potencialmente mas rapido |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | safetensors (~19,5 GB) | Apache-2.0 | Pesos originales y adaptadores; compatible con mas motores |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | safetensors | no disponible | Modelo base con guardrails de seguridad |

## Limitaciones y advertencias

- Ausencia total de guardrails: los pesos tienen los rechazos eliminados; no debe desplegarse a usuarios finales sin salvaguardas propias.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para esta release.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea deficiente.
- Sesgos: no documentados, pero el fine-tune sin censura puede amplificar sesgos presentes en el modelo base.
- Restricciones de hardware: el artefacto `.ninfer` solo funciona en GPUs Blackwell SM120 con CUDA 13 y el motor NInfer; no es portable a otros runtimes.
- Limitacion de KV cache: `k8v4` y `nvfp4` en atencion completa no estan soportados para Inkling2, aunque el CLI acepte esos nombres globalmente; el modelo los rechaza.
- La variante A16Only carece de calibracion W4A4, por lo que puede ser mas lenta en runtime que el artefacto oficial calibrado, aunque numericamente fiel.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de guardrails traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- No se duplican los safetensors originales ni los adaptadores de entrenamiento en este repositorio; para reentrenar o usar otros motores hay que acudir al repositorio de nokeepai.
- El modelo base es de Thinking Machines Lab; conviene verificar los terminos de la release original antes de un uso comercial a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Inkling-2-Mini-Unbound-V3.1-Ninfer-V3
- Rama A16Only: https://huggingface.co/Gabt123/Inkling-2-Mini-Unbound-V3.1-Ninfer-V3/tree/A16Only
- Rama AllowA4: https://huggingface.co/Gabt123/Inkling-2-Mini-Unbound-V3.1-Ninfer-V3/tree/AllowA4
- Modelo base (fine-tune sin censura): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Artefacto NInfer oficial: https://huggingface.co/neroued/Inkling-2-Mini-NInfer
- Model card original de nokeepai: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/resolve/main/NOKEEPAI_MODEL_CARD.md
