# ashishshroti14/Qwen3.5-2B-WSP

## Resumen

Qwen3.5-2B-WSP es una reparacion quirurgica del modelo Qwen/Qwen3.5-2B mediante una tecnica denominada Weight-Space Programming (WSP), que modifica directamente los pesos del modelo sin retropropagacion, sin fine-tuning y sin aprendizaje por refuerzo. El autor, ashishshroti14, aplica esta tecnica para corregir una patologia concreta del modelo base: los bucles de repeticion y razonamiento que aparecen durante la decodificacion voraz (greedy), que provocan truncamientos masivos de la salida y un cierre incompleto de las etiquetas think.

La intervencion afecta unicamente a 262.144 de los 2.213.241.664 parametros del modelo, es decir, un 0,0118% del total. Se editan exclusivamente las matrices `mlp.down_proj` de las capas 15 y 19, que corresponden a capas de atencion completa dentro de la arquitectura hibrida del Qwen 3.5. El resultado es un modelo que mantiene intacta la mayor parte de su comportamiento original pero que mejora drasticamente en tareas de razonamiento matematico y seguimiento de instrucciones, con incrementos de mas de 40 puntos en GSM8K y MATH-500.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con transformers, vLLM, SGLang y llama.cpp. Su relevancia actual radica en que demuestra que intervenciones minimas y deterministas sobre el espacio de pesos pueden corregir fallos sistematicos de decodificacion sin necesidad de reentrenar, lo que abre una via de bajo coste para el mantenimiento de modelos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Gated DeltaNet + atencion completa), familia Qwen 3.5 |
| Parametros totales | 2.213.241.664 (2.274.069.824 segun safetensors) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, NF4 4-bit (BitsAndBytes), W4A16-RTN 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion completa, un diseno orientado a reducir el coste computacional del contexto largo manteniendo la capacidad de atencion global en capas seleccionadas. Sobre esta base, la intervencion WSP no reentrena el modelo: aplica una tecnica de diagnostico contrastivo en el flujo residual dentro de las etiquetas think, identificando direcciones de bucle mediante una puntuacion `z_diff`. A continuacion, realiza un steering condicional de columnas sobre las matrices `mlp.down_proj` de las capas 15 y 19.

Los hiperparametros del parche son `alpha=1.5`, `think_weight=0.5` y `vec_source=resid_loop_dir`, con 64 columnas modificadas por capa. No hay datos publicados sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base en la informacion disponible. La innovacion tecnica destacable es precisamente el metodo WSP: una edicion determinista y de gradiente cero que corrige el comportamiento de decodificacion sin alterar el conocimiento adquirido durante el preentrenamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo thinking activable y desactivable.
- Razonamiento matematico: resolucion de problemas de aritmetica (GSM8K) y matematicas de competicion (MATH-500, AIME).
- Razonamiento cientifico de nivel avanzado (GPQA Diamond) y conocimiento en 14 dominios (MMLU-Pro).
- Generacion de codigo en Python con soporte de `pass@1` en HumanEval.
- Seguimiento estricto de instrucciones con formato verificable (IFEval).
- Capacidad multimodal de entrada image-text-to-text segun el pipeline declarado, aunque no se detallan las capacidades de vision en la model card.
- Mitigacion de bucles de repeticion: cierre correcto de las etiquetas think en el 92,4% de los casos en MATH-500 frente al 9,4% del modelo base.
- Compatibilidad con decodificacion voraz estandar (`temperature=0`, `presence_penalty=0`) sin necesidad de penalizaciones de repeticion en inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos en produccion: el modelo pasa de un 35,86% a un 78,17% en GSM8K y de un 19,40% a un 61,40% en MATH-500, lo que lo hace viable para tutoria automatica o verificacion de calculos donde el modelo base fallaba por truncamiento.
- Generacion de codigo en pipelines de CI/CD: con un 56,71% en HumanEval y una reduccion de tokens de salida de 2189 a 1505 (1,45x mas rapido), es adecuado para autocompletado y generacion de tests en entornos con latencia ajustada.
- Evaluacion de razonamiento cientifico: el 28,28% en GPQA Diamond (frente al 18,69% base) permite usarlo como asistente de preguntas de nivel doctoral en dominios STEM.
- Despliegue en hardware de consumo: con cuantizacion NF4 4-bit mantiene un 68,3% en GSM8K y un 52,5% en MATH-500, lo que posibilita ejecutarlo en GPUs consumer con VRAM limitada.
- Servicio de atencion al cliente con razonamiento controlado: el modo no-thinking mantiene el rendimiento base (23,33% en MMLU-Pro frente a 22,14%) y reduce la salida a unos 489 tokens, util para respuestas rapidas y deterministas.
- Investigacion en interpretabilidad mecanica: los artefactos `wsp_patch.pt` y `wsp_patch_summary.json` permiten reproducir el diagnostico de bucles y estudiar como direcciones del flujo residual afectan a la decodificacion.
- Evaluacion comparativa de modelos pequenos: sirve como referencia de que un modelo de 2B puede alcanzar cotas de razonamiento competitivas tras una reparacion dirigida, util en estudios de eficiencia.

## Benchmarks y rendimiento

Evaluacion completa sobre conjuntos de test retenidos, decodificacion voraz (`temp=0`, `presence_penalty=0.0`, `max_tokens=4096`):

| Benchmark | Split | Base | WSP | Delta |
|---|---|---|---|---|
| GSM8K | Test completo (n=1319) | 35,86% | 78,17% | +42,31 pts |
| MATH-500 | Test completo (n=500) | 19,40% | 61,40% | +42,00 pts |
| IFEval (Prompt-Strict) | Completo (n=541, OOD) | 15,34% | 51,94% | +36,60 pts |
| IFEval (Inst-Strict) | Completo (n=541, OOD) | 25,42% | 58,87% | +33,45 pts |

Pruebas adicionales con muestreo oficial de Qwen (`temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5`) y modo no-thinking:

| Benchmark | Modo | Base | WSP | Delta | Tokens medios |
|---|---|---|---|---|---|
| MATH-500 (n=500) | Muestreo oficial (8k) | 42,40% | 71,60% | +29,20 pts | 6663 -> 3555 |
| AIME 2024+2025 (n=60) | Muestreo oficial (8k) | 0,00% | 16,67% | +16,67 pts | 8192 -> 7478 |
| AIME 2024+2025 (n=60) | Voraz (8k) | 0,00% | 15,00% | +15,00 pts | 8192 -> 7512 |
| GPQA Diamond (n=198) | Voraz (8k, OOD) | 18,69% | 28,28% | +9,59 pts | 8192 -> 6945 |
| MMLU-Pro (n=420) | Thinking, voraz (4k, OOD) | 36,67% | 45,48% | +8,81 pts | 4041 -> 2460 |
| MMLU-Pro (n=420) | No-thinking | 22,14% | 23,33% | +1,19 pts | 495 -> 489 |
| HumanEval (n=164) | Voraz (4k, OOD) | 53,66% | 56,71% | +3,05 pts | 2189 -> 1505 |

Auditoria de cuantizacion (GSM8K n=300, MATH-500 n=200, vLLM, voraz):

| Precision | GSM8K Base -> WSP | MATH-500 Base -> WSP |
|---|---|---|
| BF16 | 39,3% -> 78,0% | 26,5% -> 59,5% |
| FP8 | 35,3% -> 78,7% | 26,5% -> 62,5% |
| NF4 4-bit | 33,3% -> 68,3% | 23,5% -> 52,5% |
| W4A16-RTN 4-bit | 3,3% -> 40,0% | 1,5% -> 30,0% |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,5 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en FP8: aproximadamente 2,3 GB para pesos, recomendado por el autor por superar a BF16 en rendimiento con la mitad de VRAM.
- VRAM estimada en NF4 4-bit: aproximadamente 1,2 GB para pesos, viable en GPUs consumer de gama media.
- GPU recomendadas: A100 o H100 para despliegue en produccion con vLLM o TGI; RTX 4090, RTX 3090 o RTX 4080 para FP8 y BF16 en local.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP8 y en tarjetas con 6 GB o mas en NF4.
- Opciones de despliegue: vLLM, transformers, SGLang, llama.cpp, Ollama (via conversion GGUF no documentada en la model card).
- Latencia y throughput: no se publican cifras absolutas; se reportan reducciones relativas de tokens de salida de 1,45x a 1,87x mas rapidas en HumanEval y MATH-500 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-WSP | 2,21B | No disponible | 78,17% | 61,40% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,21B | No disponible | 35,86% | 19,40% | Apache 2.0 | Hugging Face |
| Alternativas de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos de tamano comparable en la informacion proporcionada, por lo que la comparativa se limita al modelo base y su version reparada.

## Limitaciones y advertencias

- El parche WSP esta disenado especificamente para corregir la patologia de bucles de Qwen3.5-2B; no se garantiza que generalice a otros modelos o variantes de la familia.
- Los resultados de AIME siguen siendo bajos en terminos absolutos (16,67% con muestreo oficial), por lo que no es adecuado para matematicas de competicion de alto nivel sin verificacion externa.
- El rendimiento en modo no-thinking apenas mejora (23,33% frente a 22,14% en MMLU-Pro), lo que sugiere que la reparacion esta orientada al modo thinking.
- Riesgo de alucinacion inherente a un modelo de 2B: no se han publicado evaluaciones de factualidad ni de calibracion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Longitud de contexto: no disponible; condiciona el diseno de aplicaciones con documentos largos.
- La cuantizacion W4A16-RTN degrada gravemente el modelo base (3,3% en GSM8K) aunque el parche lo recupera parcialmente (40,0%); no se recomienda W4A16-RTN si se busca maxima precision.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en dominios no evaluados.
- El modelo tiene 0 likes y 85 descargas en el momento de la consulta, lo que indica validacion externa limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashishshroti14/Qwen3.5-2B-WSP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper de referencia citado (Takehi et al., MIT CSAIL, nov. 2026): "Sparks of Weight-Space Programming" (no se proporciona URL directa en la model card)
- Artefactos de reproducibilidad incluidos en el repositorio: `wsp_patch.pt`, `wsp_patch_summary.json`, `eval_results.json`, `eval_harder_results.json`, `quant_audit_results.json`
