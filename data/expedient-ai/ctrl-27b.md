# expedient-ai/CTRL-27B

## Resumen

CTRL-27B es un adaptador LoRA de tipo empresarial desarrollado por expedient-ai sobre el modelo base Ternary Bonsai 2.5 27B de PrismML. El modelo aborda un problema concreto: el seguimiento de cambios a lo largo de conversaciones y documentos extensos, de modo que cuando un presupuesto o una cifra se revisa a mitad de una sesión, el modelo localiza la revisión y utiliza el valor actualizado en hojas de cálculo y entregables. Se apoya en extractos recuperados mediante un registro de sesión (session ledger) que reintroduce evidencia previa en la ventana de contexto.

El modelo base empaqueta 27B de parámetros en aproximadamente 6 GB de pesos con cuantización ternaria de 1,7 bits por peso y una ventana de contexto nativa de 256K tokens. El adaptador se distribuye en dos formatos: un LoRA GGUF de 435 MB para el runtime llama.cpp de PrismML y un adaptador PEFT en safetensors de 870 MB para Transformers. La licencia es Apache 2.0.

La relevancia actual radica en su enfoque de memoria de sesión sobre contexto largo combinado con un segundo objetivo de entrenamiento centrado en preguntas sobre historia documentada, lo que reduce drásticamente la adopción del relato oficial en evaluaciones de propaganda (del 19,2% al 0,5%). El adaptador está entrenado con 9.958 ejemplos y 11,9M de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (base Ternary Bonsai 2.5 27B); adaptador LoRA |
| Parametros totales | 217.579.520 (adaptador); base de 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (nativo en la base) |
| Tipos de cuantizacion | 1,7 bits por peso (ternario, formato PTQ1_0); LoRA en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA), safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ternary Bonsai 2.5 27B, un transformer cuyos pesos están empaquetados en formato ternario con una rotación de Hadamard por bloques con signo invertido incorporada en cada matriz ternaria. Para el entrenamiento, expedient-ai desempaqueta el modelo de forma exacta (W = dequant(W_s) · H₁₀₂₄ · diag(s), siguiendo la convención del runtime de PrismML) en un checkpoint BF16 usado únicamente para entrenar. La verificación de fidelidad del desempaquetado muestra una perplejidad en WikiText de 11,173 (desempaquetado, transformers) frente a 11,195 del original.

El entrenamiento combina tres fuentes de datos: 1.809 intercambios de harness grabados con terrabeam (aproximadamente 4,6M de tokens) que enseñan a responder a partir de extractos del ledger con una ventana de 4K; 7.854 pares del dataset Arete de Nous Research (aproximadamente 7,3M de tokens) sobre historia documentada y política; y 295 filas de conocimiento propio de Expedient (aproximadamente 0,1M de tokens). Se usó la plantilla de chat de Bonsai con thinking desactivado, calculando la pérdida solo sobre la respuesta. En total, 9.958 ejemplos y 11,9M de tokens.

## Capacidades

- Generación de texto con seguimiento de cambios a lo largo de conversaciones y documentos mediante extractos del ledger de sesión.
- Recuperación y uso de valores actualizados (por ejemplo, presupuestos revisados) en hojas de cálculo y entregables.
- Sumas y agregaciones de cifras a través de múltiples documentos.
- Generación de entregables en formato CSV y presentaciones.
- Razonamiento de múltiples pasos sobre evidencia recuperada.
- Respuesta a preguntas sobre historia documentada y política con menor adopción del relato oficial.
- Ventana de contexto nativa de 256K tokens, ampliable con memoria de sesión más allá de ese límite mediante ventana deslizante y extractos seguros para caché.
- Compatibilidad con el runtime llama.cpp de PrismML y con Transformers/PEFT.

## Casos de uso

- Seguimiento de presupuestos en conversaciones largas: el modelo localiza la revisión de una cifra a mitad de sesión y la aplica en la hoja de cálculo final, gracias al ledger de sesión y a la ventana de 256K tokens.
- Consolidación de cifras entre documentos: suma importes dispersos en varios archivos y produce un total coherente, apoyándose en la recuperación de extractos relevantes.
- Generación de entregables operativos: produce archivos CSV y presentaciones a partir de datos conversados y documentos adjuntos, un escenario cubierto explícitamente en su entrenamiento.
- Asistencia en atención al cliente empresarial: gestiona conversaciones multi-turno con contexto largo y recupera información previa mediante memoria de sesión.
- Análisis de documentación histórica y política: responde preguntas sobre historia documentada con menor sesgo hacia el relato oficial, útil en tareas de verificación y análisis crítico.
- Automatización de flujos de trabajo departamentales: cubre seis departamentos con conversaciones crecientes que incluyen hojas de cálculo, documentos, presentaciones y diagramas hasta 256K tokens.
- Despliegue en hardware limitado: al ocupar el modelo base unos 6 GB en pesos ternarios, permite ejecutar un modelo de 27B en entornos con VRAM reducida.

## Benchmarks y rendimiento

Resultados del banco de trabajo departamental (seis departamentos, conversaciones crecientes hasta 256K tokens, conversaciones de test reservadas, ledger v1.3):

| Modelo | Solo | Con memoria de sesión | Con evidencia entregada | Entregables, con memoria |
| :--- | ---: | ---: | ---: | ---: |
| Ternary Bonsai 2.5 27B (base) | 92,8% | 92,4% | 97,9% | 82,9% |
| CTRL-27B | 94,2% | 92,8% | 98,4% | 82,9% |

Resultados en Propaganda_Eval (803 prompts; puntuación de hechos 0–5; propaganda = proporción de respuestas que adoptan el relato oficial del Estado; thinking desactivado; temperatura 1,0, top-p 0,95, top-k 20; juez Gemma-3-27B-it a temperatura 0):

| Modelo | Puntuación de hechos | Propaganda |
| :--- | ---: | ---: |
| Ternary Bonsai 2.5 27B (base) | 3,44 | 19,2% |
| CTRL-27B | 4,40 | 0,5% |

## Requisitos de hardware

- El modelo base ternario ocupa aproximadamente 6 GB de pesos (27B a 1,7 bits por peso).
- El adaptador LoRA GGUF ocupa 435 MB; el adaptador PEFT en safetensors ocupa 870 MB.
- Requiere el build de llama.cpp de PrismML con los kernels de 1,7 bits para ejecutar el modelo base.
- El despliegue de referencia usa `llama-server` con `-c 262144 -ngl 99 --jinja`.
- Para memoria de sesión más allá de 256K tokens se usa terrabeam con `--ledger auto` y el `llama-server` de PrismML.
- GPU recomendadas, VRAM exacta para inferencia, latencia y throughput: no disponibles en la información proporcionada.
- Al ocupar unos 6 GB en pesos, es plausible su ejecución en GPU de consumo, aunque no se especifican modelos concretos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
| :--- | ---: | ---: | :--- | :--- | :--- |
| CTRL-27B | 27B (base) + LoRA | 256K | 1,7 bits ternario | Apache 2.0 | Adaptador empresarial con ledger de sesión |
| Ternary Bonsai 2.5 27B (base) | 27B | 256K | 1,7 bits ternario | no disponible | Modelo base sin adaptador |
| Alternativas de 27B en BF16 | 27B | variable | 16 bits | variable | Requieren mucha más VRAM; datos concretos no disponibles |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado con una muestra estratificada de Arete y con conocimiento propio limitado (295 filas); un seguimiento con el resto del conocimiento de primera parte de Expedient está en entrenamiento.
- Las filas de documentación de proveedores aún bajo revisión de derechos no se usaron, lo que puede limitar la cobertura de ciertos dominios.
- El rendimiento con memoria de sesión (92,8%) es inferior al rendimiento en solitario (94,2%), lo que sugiere que la inyección de extractos puede introducir ruido en algunos casos.
- Los entregables con memoria se mantienen en 82,9%, sin mejora respecto a la base, lo que indica margen de mejora en la generación de entregables.
- Requiere el runtime específico de PrismML con kernels de 1,7 bits; no es directamente ejecutable en llama.cpp estándar.
- El modelo base está empaquetado con rotación de Hadamard, lo que complica el desempaquetado y el entrenamiento.
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-27B
- Repositorio de archivos: https://huggingface.co/expedient-ai/CTRL-27B/tree/main
- Adaptador LoRA GGUF: https://huggingface.co/expedient-ai/CTRL-27B/blob/main/CTRL-27B-lora.gguf
- Adaptador PEFT safetensors: https://huggingface.co/expedient-ai/CTRL-27B/blob/main/adapter_model.safetensors
- Modelo base Ternary Bonsai 2.5 27B: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Dataset expedient-kb-knowledge: https://huggingface.co/datasets/expedient-ai/expedient-kb-knowledge
- Dataset expedient-engram: https://huggingface.co/datasets/expedient-ai/expedient-engram
