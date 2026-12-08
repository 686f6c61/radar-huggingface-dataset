# DeepNarra/Mako

## Resumen

DeepNarra Mako 1.0 es un modelo de generacion de texto de muy pequeno tamano (28,5 millones de parametros totales, con unos 6,2 millones activos por token) desarrollado por la organizacion DeepNarra. Se presenta como un "motor de salto especulativo" orientado a inferencia en el borde (edge) y a entornos con recursos muy limitados, con un diseno centrado en maximizar la velocidad de decodificacion mas que en competir en calidad con modelos de gran escala. Su nombre interno es "Speed Predator" y su propuesta diferencial es combinar prediccion multi-token, decodificacion por busqueda de prompt y verificacion en arbol mediante una mascara de atencion DAG causal.

La arquitectura declarada es `DeepNarraMakoForCausalLM`, una variante de tipo Mixture-of-Experts hibrida (H-MoE) con 23 macro-motores y seleccion top-2 de micro-expertos mas un experto compartido. Incorpora tres mecanismos de aceleracion: cabezas de prediccion multi-token con k=4, busqueda de n-gramas en el contexto con k=50 y verificacion paralela de candidatos en un unico pase mediante una mascara DAG causal de coste O(1). Segun la model card, alcanza 287,6 tokens por segundo en una Tesla T4 en modo base.

El modelo es relevante ahora por su enfoque en eficiencia extrema: un checkpoint de 109 MB en safetensors y una version GGUF ternaria de solo 5,85 MB (BitNet b1.58, TQ1_0, 1,58 bits por peso) lo hacen desplegable en practicamente cualquier hardware. La licencia Apache 2.0 y la ausencia de resultados de benchmarks academicos publicados condicionan su evaluacion: es una pieza de ingenieria interesante para experimentar con decodificacion especulativa, no un modelo listo para tareas de alta exigencia sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepNarraMakoForCausalLM, transformer causal con H-MoE (23 macro-motores, top-2 micro-expertos + experto compartido) y decodificacion especulativa |
| Parametros totales | 28.519.611 (28,52 M) |
| Parametros activos | ~6,2 M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 (safetensors) y ternaria BitNet b1.58 TQ1_0 (GGUF, 1,58 bits/peso) |
| Idiomas soportados | Ingles y multilingue (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.330 tensores F32) y GGUF (TQ1_0) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer causal con mezcla de expertos hibrida: 23 macro-motores, cada uno con micro-expertos y seleccion top-2, mas un experto compartido de base, lo que resulta en aproximadamente 6,2 millones de parametros activos por token sobre un total de 28,5 millones. La innovacion principal reside en el subsistema de decodificacion especulativa: cabezas de prediccion multi-token con k=4 que proponen los tokens t+1 a t+4 en paralelo, busqueda de n-gramas en el contexto con ventana k=50 para borradores de coste casi nulo, y una mascara de atencion DAG causal que permite verificar arboles de candidatos en un unico pase con paridad de distribucion exacta.

Los datos de entrenamiento declarados incluyen HuggingFaceFW/fineweb-edu, CohereForAI/aya_collection y m-a-p/CodeFeedback-Filtered-Instruction, lo que sugiere un corpus orientado a texto educativo, multilingue y codigo. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la longitud de contexto nativa, un dato ausente en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, segun la declaracion multilingue de la model card.
- Razonamiento basico y generacion de codigo, dado el uso de CodeFeedback-Filtered-Instruction en el entrenamiento.
- Decodificacion especulativa integrada: prediccion multi-token (k=4) y busqueda de prompt (k=50) para acelerar la generacion.
- Verificacion paralela de candidatos mediante mascara DAG causal en un unico pase.
- Compatibilidad con endpoints y con el ecosistema transformers.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de decodificacion especulativa: el modelo sirve como banco de pruebas para estudiar MTP, PLD y verificacion DAG en un checkpoint manejable de 109 MB, sin necesidad de infraestructura grande.
- Inferencia en dispositivos de borde: con una version GGUF de 5,85 MB cabe en microcontroladores, moviles o Raspberry Pi, adecuado para generacion de texto corta offline.
- Generacion de texto embebida en herramientas CLI: su bajo consumo permite integrarlo en utilidades de linea de comandos para autocompletado o resumen de fragmentos.
- Filtrado y clasificacion de texto a gran escala: el throughput declarado de 287,6 tok/s en T4 y su tamano permiten procesar volumenes altos en tareas simples de etiquetado o normalizacion.
- Educacion e investigacion: util para demostrar tecnicas de MoE y decodificacion especulativa en cursos o articulos, dado su caracter didactico y su licencia permisiva.
- Experimentos de cuantizacion ternaria: la version BitNet b1.58 TQ1_0 permite estudiar el impacto de la cuantizacion extrema en la calidad de salida con un coste minimo.
- Autocompletado de codigo ligero: el entrenamiento con CodeFeedback sugiere utilidad en sugerencias cortas dentro de editores, siempre con validacion humana.

## Benchmarks y rendimiento

La model card declara explicitamente que no se han ejecutado evaluaciones academicas estandarizadas (MMLU, GSM8K, HumanEval, VQAv2) sobre este checkpoint. Solo se publican metricas de ingenieria verificables:

| Metrica | Valor |
|---|---|
| Throughput base en Tesla T4 | 287,6 tokens/s |
| Latencia por paso base en Tesla T4 | 55,63 ms |
| Parametros safetensors | 28.519.611 |
| Tamano safetensors | 108,94 MB (1.330 tensores F32) |
| Tamano GGUF TQ1_0 | 5,85 MB (1,58 bits/peso) |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en F32: aproximadamente 109 MB de pesos mas overhead de activaciones, cabe en cualquier GPU consumer.
- VRAM para inferencia en TQ1_0: aproximadamente 6 MB de pesos, desplegable en CPU y dispositivos embebidos.
- GPU recomendadas: Tesla T4 (medida de referencia oficial), cualquier RTX consumer, e incluso CPU.
- Cabe en GPU consumer: si, en todas las gamas actuales e historicas.
- Opciones de despliegue: transformers (safetensors), Ollama con el Modelfile incluido, llama.cpp para GGUF.
- Latencia y throughput: 55,63 ms por paso y 287,6 tok/s en T4 en modo base, antes de la aceptacion de saltos especulativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| DeepNarra Mako 1.0 | 28,52 M (6,2 M activos) | no disponible | Decodificacion especulativa H-MoE | Apache 2.0 |
| DeepNarra Narra 1.0 | 28,52 M | 128K (131.072) | H-MoE con contexto largo y GLA | Apache 2.0 |
| DeepNarra Paham 1.0 | 4,17 M | no disponible | Router de entropia de 3 marchas | Apache 2.0 |

La comparativa con modelos de otros desarrolladores en esta franja de tamano no esta disponible en la informacion proporcionada. Dentro de la propia flota DeepNarra, Mako se posiciona como la variante orientada a velocidad, frente a Narra (contexto largo) y Paham (eficiencia de enrutado).

## Limitaciones y advertencias

- Ausencia total de benchmarks academicos: no hay evidencia publicada de calidad en MMLU, GSM8K, HumanEval u otras suites, lo que impide comparar su rendimiento real.
- Tamano muy reducido (28,5 M de parametros): la calidad esperada en tareas complejas de razonamiento, matematicas o codigo es limitada frente a modelos de miles de millones de parametros.
- Riesgo elevado de alucinacion y de incoherencia en generaciones largas, inherente a su escala.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones multi-turno largas.
- Idiomas: la model card declara multilingue, pero no se detalla la cobertura ni la calidad por idioma; el ingles es el unico idioma explicitamente listado.
- La cuantizacion ternaria TQ1_0 puede degradar la calidad respecto a F32; no se publican metricas comparativas entre ambas versiones.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones hace recomendable validar el modelo en el caso de uso concreto antes de produccion.
- Los datos de entrenamiento incluyen datasets publicos; no se documenta filtrado de sesgos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DeepNarra/Mako
- Organizacion DeepNarra: https://huggingface.co/DeepNarra
- Modelo DeepNarra Narra: https://huggingface.co/DeepNarra/Narra
- Modelo DeepNarra Paham: https://huggingface.co/DeepNarra/Paham
- Modelo DeepNarra Paham-Experimental: https://huggingface.co/DeepNarra/Paham-Experimental
- Modelo DeepNarra Hiraya: https://huggingface.co/DeepNarra/Hiraya
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset aya_collection: https://huggingface.co/datasets/CohereForAI/aya_collection
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
