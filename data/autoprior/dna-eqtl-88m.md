# Autoprior/dna-eqtl-88m

## Resumen

Autoprior/dna-eqtl-88m es un modelo compacto de genómica reguladora de largo alcance desarrollado por la organización Autoprior, diseñado para tareas de predicción de expresión génica y priorización de variantes eQTL causales sobre secuencias de ADN. Forma parte de una suite controlada de modelos ("Long-Range Benchmark", LRB) con paridad de parámetros en el tronco de aproximadamente 83-88 millones, y se distribuye bajo licencia Apache 2.0 en formato safetensors con un tamaño de repositorio de 1,1 GB.

El modelo aborda un problema clásico de la genómica computacional: capturar dependencias reguladoras a larga distancia en el genoma sin incurrir en el coste computacional de modelos de mayor tamaño como Nucleotide Transformer v2 (500M). Según la model card, sus variantes alcanzan un R² ponderado por varianza de 0,5919 en expresión Bulk RNA a 98 kb (frente a 0,56-0,57 de NT-v2 500M) y un AUROC de 0,7369 en priorización de eQTL causales a 32 kb, con ventanas de contexto que van de 32 kb a 131 kb.

La relevancia actual del modelo reside en su estrategia de escalado en tiempo de test sin parámetros adicionales (pasadas recurrentes K ajustables) y en su protocolo de cuarentena cromosómica estricta (chr8-chr11 excluidos de preentrenamiento, ajuste fino y selección), lo que refuerza la validez de sus métricas de generalización. No obstante, se trata de un modelo de nicho con escasa tracción en la comunidad (15 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de largo alcance con variantes recurrentes (Loop), draft-verify y difusión de bucle (Diff-Loop); tronco compartido con cabeza específica por tarea |
| Parametros totales | ~88M en tronco (~90,1M con cabeza eQTL; 97,1M en la variante Diff-Loop-88M K=4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 kb (eQTL), 98 kb (Bulk RNA y CAGE), hasta 131 kb (CAGE) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre un tronco transformer de largo alcance con paridad de parámetros controlada entre tres variantes: Unshared-88M (control no recurrente), Loop-88M (pasadas de refinamiento con pesos compartidos, K=1..6 ajustable en inferencia sin parámetros extra) y Draft-Verify-88M (codificador rápido emparejado con una cabeza de verificación de refinamiento). La variante Diff-Loop-88M añade un mecanismo de difusión de bucle. Todas las variantes comparten presupuestos de tokens y pistas (tracks) idénticos para permitir comparaciones limpias.

El preentrenamiento se escaló de forma sistemática en cuatro fases: desde cero (0 preentrenamiento), a 3B pares de bases con conservación evolutiva, a 3B pb más 12 pistas de cromatina, a 12B pb más 32 pistas de cromatina (v3) y finalmente a 18B pb con puntuaciones phyloP. La cuarentena cromosómica es estricta: chr8, chr9, chr10 y chr11 quedan excluidos de todas las fases (preentrenamiento, ajuste fino y selección de modelo), con tamaños de evaluación de n=990 para Bulk RNA 98 kb en chr8, chr9+chr10 para eQTL 32 kb y n=1.922 para CAGE 98 kb en chr8. No se especifica en la información disponible si se emplearon RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Predicción de expresión génica Bulk RNA a partir de secuencias de ADN de 98 kb de contexto.
- Priorización de variantes eQTL causales en ventanas de 32 kb (clasificación binaria con AUROC).
- Predicción de iniciación de transcripción CAGE en contextos de 98 kb a 131 kb.
- Modelado de dependencias reguladoras de largo alcance gracias a las ventanas de contexto extendidas.
- Escalado en tiempo de test mediante pasadas recurrentes (K=1..6) sin pesos adicionales.
- Integración de pistas de cromatina (12 o 32 tracks) y conservación evolutiva (phyloP) como señal auxiliar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de secuencias biológicas, no de lenguaje.

## Casos de uso

- Priorización de variantes en estudios de asociación (GWAS): el modelo clasifica variantes eQTL causales en ventanas de 32 kb con AUROC de 0,7369, útil para filtrar señales en regiones no codificantes donde los métodos estadísticos estándar pierden potencia.
- Predicción de expresión génica en regiones distales: con contexto de 98 kb, permite estimar el efecto de elementos reguladores alejados del promotor sobre la expresión Bulk RNA en tejidos concretos.
- Anotación funcional de regiones no codificantes: el modelo puede puntuar la relevancia reguladora de segmentos genómicos, ayudando a priorizar candidatos en proyectos de anotación del genoma.
- Análisis de iniciación de transcripción: la variante CAGE (98-131 kb) permite predecir sitios de inicio de transcripción y comparar patrones entre condiciones, útil en estudios de regulación transcripcional.
- Evaluación de arquitecturas en investigación metodológica: la suite controlada (Unshared, Loop, Draft-Verify, Diff-Loop) sirve como banco de pruebas reproducible para comparar estrategias recurrentes frente a no recurrentes con presupuestos idénticos.
- Filtrado previo en pipelines de secuenciación: integrado como etapa de scoring, el modelo puede reducir el espacio de variantes candidatas antes de validaciones experimentales costosas (p. ej., ensayos MPRA).
- Estudio de efectos de variantes en contextos largos: para variantes en desequilibrio de ligamiento con elementos distales, el contexto de 98 kb captura interacciones que modelos de ventana corta no resuelven.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el Long-Range Benchmark (LRB) con cuarentena cromosómica:

| Tarea | Modelo | Params | Metrica | Valor |
|---|---|---|---|---|
| Bulk RNA 98 kb (chr8, n=990) | Diff-Loop-88M (K=4) | 97,1M | var-w R² | 0,5919 |
| Bulk RNA 98 kb | Loop-88M (K=2) | ~88M | var-w R² | 0,5910 |
| Bulk RNA 98 kb | Draft-Verify-88M (K=3) | ~88M | var-w R² | 0,5887 |
| Bulk RNA 98 kb | Unshared-88M (control) | ~88M | var-w R² | 0,5792 |
| Bulk RNA 98 kb | NT-v2 500M (referencia) | 500M | var-w R² | 0,56-0,57 |
| Bulk RNA 98 kb (18B pb phyloP) | Diff-Loop-88M | ~88M | var-w R² | 0,6270-0,6376 |
| eQTL causal 32 kb | Draft-Verify-88M + Chromatin Delta | ~88M | AUROC | 0,7369 |
| eQTL causal 32 kb | Draft-Verify-88M (vanilla) | ~88M | AUROC | 0,7298 |
| eQTL causal 32 kb | Unshared-88M (control) | ~88M | AUROC | 0,7254 |
| eQTL causal 32 kb | HyenaDNA (referencia) | no disponible | AUROC | 0,72 |
| eQTL causal 32 kb | Caduceus-PS (referencia) | no disponible | AUROC | 0,70-0,72 |
| CAGE 98 kb (chr8, n=1.922) | Diff-Loop-88M | ~88M | var-w R² | 0,2503 |
| CAGE 98 kb | Diff-Loop-88M | ~88M | mean-track R² | 0,2309 |
| CAGE 98 kb | Unshared-88M (control) | ~88M | var-w R² | 0,2360 |
| CAGE 98 kb | HyenaDNA (referencia) | no disponible | var-w R² | 0,22 |
| Bulk RNA 98 kb (escalado K) | Loop-88M K=1 -> K=3 | ~88M | var-w R² | 0,5303 -> 0,6270 |

## Requisitos de hardware

- VRAM estimada para inferencia: con ~88-97M parámetros en precisión FP16, el modelo ocupa aproximadamente 180-200 MB de pesos; en FP32, en torno a 350-390 MB. La VRAM real depende del tamaño de lote y de la longitud de secuencia (contextos de 98-131 kb generan activaciones de atención considerables).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede alojar el modelo en FP16; para contextos de 98-131 kb con lotes grandes se recomienda A100 40/80 GB, H100 o RTX 4090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, siempre que se ajuste el tamaño de lote a la longitud de contexto.
- Opciones de despliegue: no se especifican en la model card; al ser safetensors, es compatible con PyTorch/Hugging Face Transformers y potencialmente con vLLM o TGI si se adapta la arquitectura, aunque no hay confirmación oficial. llama.cpp y Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bulk RNA 98 kb (var-w R²) | eQTL 32 kb (AUROC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Autoprior/dna-eqtl-88m (Diff-Loop-88M K=4) | ~88-97M | 32-131 kb | 0,5919 (12B bp); 0,6270-0,6376 (18B pb phyloP) | 0,7369 | Apache 2.0 | Hugging Face |
| Nucleotide Transformer v2 | 500M | no disponible | 0,56-0,57 | dentro de 0,31 pp del mejor | no disponible en la ficha | Hugging Face |
| HyenaDNA | no disponible | no disponible | no disponible | 0,72 | no disponible en la ficha | Hugging Face |
| Caduceus-PS | no disponible | no disponible | no disponible | 0,70-0,72 | no disponible en la ficha | Hugging Face |

La comparación se basa exclusivamente en los valores citados en la model card de Autoprior; los datos de contexto, licencia y disponibilidad de los modelos de referencia no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con muy baja adopción: 15 descargas y 0 likes en el momento de la consulta, lo que limita la validación independiente de los resultados reportados.
- Los benchmarks proceden de la propia model card del autor; no se han verificado de forma independiente en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; en genómica, los sesgos de representación de poblaciones en los datos de entrenamiento pueden afectar a la generalización entre ancestrías.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero existe riesgo de sobreajuste a las pistas de cromatina y conservación usadas en el preentrenamiento, lo que puede inflar métricas en dominios similares al entrenamiento.
- Limitaciones de contexto: las ventanas máximas documentadas son 131 kb; secuencias más largas requieren truncamiento o segmentación, lo que puede perder interacciones reguladoras distales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar las dependencias de datos (pistas de cromatina, phyloP) por posibles restricciones de sus fuentes originales.
- Caveat para producción: no hay documentación sobre cuantización, latencia, throughput ni pipelines de despliegue; la integración en producción requeriría trabajo de ingeniería adicional y validación propia.
- El modelo no procesa lenguaje natural ni soporta instrucciones, por lo que no debe confundirse con un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Autoprior/dna-eqtl-88m
- Organización Autoprior en Hugging Face: https://huggingface.co/Autoprior
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
