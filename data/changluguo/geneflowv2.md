# ChangluGuo/GeneFlowV2

## Resumen

GeneFlowV2 es un modelo generativo de flujo (flow matching) que sintetiza imágenes de histología controlables mediante perfiles de expresión génica (RNA). Lo desarrolla Changlu Guo y colaboradores (DTU y Universidad de Copenhague) y se publica como parte de un artículo de ICLR 2027. El modelo resuelve el problema inverso de la transcriptómica espacial: dada una expresión génica medida por Xenium o HEST-1K, generar la imagen H&E correspondiente, y viceversa mediante edición contrafactual.

La relevancia radica en que permite simular contrafactuales biológicos: editar la expresión génica de una región y observar cómo cambia la morfología del tejido, algo útil para validación de biomarcadores y análisis de sensibilidad a tratamientos. Internamente el código lo denomina `geneflowv4`/`GeneFlowV4`, aunque el artículo lo llama GeneFlowV2.

El repositorio (5,1 GB) incluye cuatro checkpoints entrenados sobre paneles génicos de distinto tamaño (282, 382, 377 y 5.006 genes) y dos datasets asociados. No es un modelo de lenguaje: es un modelo de imagen a imagen con condicionamiento por RNA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching condicionado por RNA con cross-attention enrutada por expresión (K = 128 genes enrutados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionamiento por panel génico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT (código y checkpoints C1, C2, P1); HEST-1K sujeto además a CC BY-NC-SA 4.0 |
| Formato de pesos | `.pt` (PyTorch, checkpoints originales sin modificar) |

## Arquitectura y entrenamiento

GeneFlowV2 es un modelo generativo de flow matching para imágenes de histología condicionado por la expresión de un conjunto de genes. La innovación principal es una cross-attention enrutada por expresión con K = 128 genes enrutados, que selecciona dinámicamente qué genes condicionan la generación en cada paso. El objetivo de entrenamiento combina el flow loss con un ranking loss matched-versus-shuffled de peso 0,5, y la selección de checkpoint usa flow loss + 5 × ranking loss.

Se han publicado cuatro checkpoints con configuraciones de entrenamiento distintas: AdamW a 3e-5, EMA 0,999, bfloat16 AMP y semilla 42 en todos ellos. Los batch sizes y épocas varían: C1 (batch 8, 50 épocas, paciencia 15), C2 (batch 8, 80 épocas, paciencia 5), P1 (batch 4, 50 épocas, paciencia 5) y HEST-1K (batch 8, 50 épocas, paciencia 5). Cada checkpoint almacena el SHA-256 del manifiesto de partición con el que se entrenó, y la generación utiliza los pesos EMA (`ema_model_state_dict`).

Los paneles génicos difieren por checkpoint: C1 con 282 genes, C2 con 382, P1 con 5.006 y HEST-1K con 377. El checkpoint HEST-1K se evalúa en modo zero-shot sobre TENX125 (tejido amigdalino de un paciente no visto), con un panel fijo de 8.192 células.

## Capacidades

- Generación de imágenes histológicas H&E condicionadas por perfiles de expresión génica (RNA a imagen).
- Edición contrafactual: modificar la expresión génica de entrada y observar el cambio morfológico resultante.
- Ranking matched-versus-shuffled para verificar la coherencia entre RNA e imagen generada.
- Evaluación zero-shot en pacientes no vistos (demostrada en TENX125 con el checkpoint HEST-1K).
- Soporte de paneles génicos de tamaño variable (282 a 5.006 genes según checkpoint).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Validación de biomarcadores: dado un perfil de expresión génica alterado, generar la imagen histológica esperada para comprobar si la morfología predicha coincide con la observada en cohortes reales.
- Análisis de sensibilidad a tratamientos: aplicar ediciones contrafactuales sobre genes diana y visualizar el efecto morfológico antes de experimentos in vitro.
- Aumento de datos en patología computacional: sintetizar imágenes H&E etiquetadas por expresión génica para entrenar clasificadores con clases poco representadas.
- Simulación de pacientes no vistos: el checkpoint HEST-1K permite generar morfología coherente con perfiles de RNA de pacientes fuera del conjunto de entrenamiento.
- Estudio de heterogeneidad espacial: condicionar la generación por regiones con perfiles génicos distintos para explorar variabilidad dentro de un mismo tejido.
- Investigación en transcriptómica espacial: comparar la imagen generada con la real para detectar discrepancias entre expresión y morfología en datasets Xenium o HEST-1K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de selección de checkpoint (flow loss y ranking loss) y el panel zero-shot de TENX125, pero no incluye tablas de resultados numéricos comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 5,1 GB y los checkpoints se cargan con `torch.load(..., map_location="cpu")`, lo que sugiere que la inferencia puede ejecutarse en CPU aunque con mayor latencia.
- GPU recomendadas: no disponible; el entrenamiento usó bfloat16 AMP, por lo que se recomienda una GPU con soporte bfloat16 (Ampere o posterior, como A100, H100 o RTX 30/40).
- Cabe en GPU consumer: no confirmado, pero el tamaño del repositorio (5,1 GB) es compatible con GPUs consumer de 8-16 GB si se carga un solo checkpoint.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de imagen); el despliegue se realiza mediante los scripts de inferencia del repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. GeneFlowV2 opera en el cruce entre generación de imágenes histológicas y transcriptómica espacial, una categoría con pocos modelos públicos; no se dispone de alternativas documentadas con las que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos: no documentados explícitamente; al entrenarse con datasets específicos (Xenium Melanoma, HEST-1K), el modelo puede reflejar sesgos de esos tejidos y pacientes.
- Riesgo de alucinación morfológica: al ser un modelo generativo, puede producir estructuras histológicas plausibles pero inexistentes; no debe usarse como sustituto de diagnóstico.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); el condicionamiento depende del panel génico exacto esperado por cada checkpoint (`gene_names.json`).
- Restricciones de licencia: el checkpoint HEST-1K se entrenó con datos de HEST-1k bajo CC BY-NC-SA 4.0, por lo que su uso comercial está restringido y debe cumplir los términos de HEST-1k; el resto (código, C1, C2, P1) es MIT.
- Caveats para producción: los checkpoints son los originales de entrenamiento sin modificar; la generación debe usar los pesos EMA; el modelo se denomina `geneflowv4` en el código y GeneFlowV2 en el artículo, lo que puede causar confusión en integraciones.
- El checkpoint HEST-1K no debe usarse en TENX125 para entrenamiento ni selección (solo evaluación zero-shot).

## Enlaces

- Hugging Face: https://huggingface.co/ChangluGuo/GeneFlowV2
- Paper (OpenReview): https://openreview.net/forum?id=UjbhM3TSyJ
- Código (GitHub): https://github.com/clguo/GeneFlowV2
- Página del proyecto: https://clguo.github.io/GeneFlowV2/
- Dataset Xenium Melanoma: https://huggingface.co/datasets/ChangluGuo/GeneFlowV2-Xenium-Melanoma
- Dataset HEST1K: https://huggingface.co/datasets/ChangluGuo/GeneFlowV2-HEST1K
- Dataset HEST-1k original: https://huggingface.co/datasets/MahmoodLab/hest
