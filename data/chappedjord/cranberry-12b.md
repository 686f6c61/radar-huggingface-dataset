# chappedjord/cranberry-12b

## Resumen

Cranberry-12B es un adaptador LoRA de dominio específico publicado por chappedjord (Preventative Value Labs, PVL) sobre el modelo base google/gemma-4-12b-it. El repositorio combina un adaptador PEFT (65,6 millones de parámetros entrenables) con pesos del modelo base en formato GGUF cuantizado Q4_K_M, de modo que el conjunto funcione como un motor de inferencia de 12B parámetros orientado a ingeniería de sistemas: seguridad de memoria en C/C++, verificación formal de invariantes y auditoría de contratos inteligentes EVM.

La propuesta técnica del autor gira en torno a un canal de razonamiento interno separado del canal de respuesta al usuario, junto con una técnica denominada Reasoning Synthetic Memory (RSM) que inyecta especificaciones matemáticas verificadas directamente en la caché KV mediante prefill paralelo. Según la model card, esta combinación permitiría resolver la suite LiveBench/Coding completa (128 problemas) con un 100% de aciertos sobre una única GPU de consumo RTX 3060 de 12 GB.

El modelo es relevante en el contexto de los asistentes especializados en código de sistemas y verificación formal, donde el razonamiento paso a paso convencional consume mucho cómputo en espacios de búsqueda combinatorios. La licencia es Apache 2.0 y el único idioma declarado es el inglés. Conviene tratar con cautela las cifras de rendimiento y el marco económico descritos en la model card, ya que no vienen acompañados de artefactos de evaluación reproducibles en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 12B) con adaptador LoRA PEFT |
| Parametros totales | 12B en el modelo base; 65.568.768 en el adaptador (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M para el base; adaptador GGUF cuantizado (~250 MB) y safetensors FP16/BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (base y adaptador), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura del transformer decoder-only de Gemma 4 12B instruction-tuned, sobre el que se aplica un ajuste fino mediante LoRA con rango 16 y alpha 16, dirigido a siete módulos: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El adaptador suma 65.568.768 parámetros, coherentes con el tamaño de archivo de aproximadamente 250 MB en BF16. El repositorio distribuye tanto el adaptador PEFT para Transformers como una versión GGUF del adaptador para llama.cpp, llama-server y Ollama, además del base cuantizado Q4_K_M de unos 6,8 GB.

La innovación declarada es el canal de razonamiento interno delimitado por etiquetas de canal propias (channel thought), que separa la auditoría formal de invariantes de la respuesta final con explicación y parche compilable. Sobre esto se añade Reasoning Synthetic Memory (RSM), un mecanismo de prefill que inserta lemas de reducción matemática verificados en la caché KV en paralelo, evitando la exploración autoregresiva del espacio de búsqueda. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de código en C, C++, Solidity y Python orientada a seguridad de memoria y contratos inteligentes.
- Verificación formal de invariantes: comprobación de límites, aritmética de punteros, fugas de memoria, reentrancy y control de acceso.
- Canal de razonamiento interno separado del canal de respuesta, con auditoría matemática y explicación final.
- Producción de parches compilables listos para aplicar sobre el código auditado.
- Soporte de prefill de especificaciones (RSM) para inyectar invariantes verificados en la caché KV.
- Razonamiento multi-paso sobre problemas algorítmicos (grafos, ventanas deslizantes, tries binarios, BFS con heaps).
- Generación de texto conversacional en inglés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales, de audio o de visión: no disponibles.

## Casos de uso

- Auditoría de seguridad en C/C++: el modelo recibe un fragmento de código y devuelve un análisis de aritmética de punteros, límites de buffers y fugas de memoria, junto con un parche compilable, aprovechando su ajuste específico en memory safety.
- Revisión de contratos inteligentes EVM: detección de reentrancy, desbordamientos de enteros y fallos de control de acceso en Solidity, con explicación del vector de ataque y propuesta de corrección.
- Generación de tests de invariantes: a partir de una especificación formal, el modelo produce clases ejecutables en Python o C++ contra arneses de pruebas unitarias, útil en pipelines de verificación continua.
- Asistencia en resolución de problemas algorítmicos: con el mecanismo RSM se pueden inyectar lemas de reducción y obtener implementaciones verificadas para problemas de grafos, ventanas deslizantes o tries, reduciendo el coste frente a la exploración autoregresiva.
- Integración en CI/CD de auditoría estática: el adaptador GGUF puede desplegarse con llama-server y ejecutarse sobre diffs de código en cada pull request, aprovechando su huella de 12 GB de VRAM en hardware de consumo.
- Formación y revisión de código de sistemas: el canal de explicación permite a desarrolladores junior entender la causa raíz de una vulnerabilidad mientras el canal de razonamiento documenta la comprobación formal.
- Despliegue en entornos con restricciones energéticas: la model card reporta 40,4 W de consumo activo en una RTX 3060, lo que lo hace apto para nodos de borde o estaciones de trabajo sin clúster dedicado.

## Benchmarks y rendimiento

Los datos de la model card no son reproducibles de forma independiente en la información disponible; se presentan tal como los declara el autor.

| Benchmark | Cranberry 12B (RTX 3060) | Baseline empresarial (8 GPU) |
|---|---|---|
| LiveBench/Coding (128 problemas) | 128/128 (100,0%) | Variable estocástico |
| Latencia media por consulta | 2,50 s | 4,00 s |
| Consumo activo | 40,4 W | ~7.000 W |
| Energía por tarea (250 tok) | 101 J | 28.000 J |
| Energía suite completa (128 tareas) | 12.928 J | 1.157.000 J |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras suites estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 12 GB para el conjunto base Q4_K_M más adaptador; el adaptador solo ocupa ~250 MB.
- GPU recomendadas: RTX 3060 de 12 GB (referencia del autor), RTX 4070 Ti, RTX 4080, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB de VRAM.
- Opciones de despliegue: llama.cpp, llama-server (con batching continuo), Ollama (Modelfile incluido), PyTorch y Hugging Face Transformers con PEFT.
- Latencia y throughput: 2,50 s por consulta y 40,4 W de consumo según la model card; no se dispone de medidas independientes de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cranberry-12B | 12B + LoRA 65,6M | No disponible | Sistemas, verificación formal, EVM | Apache 2.0 | Hugging Face (GGUF y PEFT) |
| Google Gemma 4 12B IT | 12B | No disponible | Propósito general | Términos Gemma | Hugging Face |
| CodeLlama 13B | 13B | 16k (versión Instruct) | Código general | Llama 2 | Hugging Face |
| DeepSeek-Coder 33B | 33B | 16k | Código general | DeepSeek License | Hugging Face |

La comparación con alternativas especializadas en verificación formal no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El único idioma declarado es el inglés; el rendimiento en castellano no está evaluado.
- La longitud de contexto no se especifica en la model card.
- Las cifras de LiveBench/Coding al 100% y el marco económico de "negentropía" no van acompañadas de artefactos de evaluación reproducibles; deben tomarse como afirmaciones del autor, no como resultados verificados.
- El modelo base Gemma 4 está sujeto a los términos de licencia de Google, que pueden imponer restricciones adicionales al uso comercial aunque el adaptador se publique como Apache 2.0.
- Riesgo de alucinación en la generación de parches: los parches deben compilarse y probarse antes de aplicarse en producción.
- El ajuste LoRA con rango 16 sobre siete módulos puede no cubrir dominios fuera de C/C++, Solidity y Python.
- No hay información sobre sesgos demográficos, de seguridad o de toxicidad.
- El repositorio tiene 411 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/chappedjord/cranberry-12b
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
