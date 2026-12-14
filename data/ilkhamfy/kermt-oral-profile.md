# ilkhamfy/kermt-oral-profile

## Resumen

KERMT oral profile es un ajuste fino multitarea completo del modelo de representacion molecular NVIDIA Contrastive KERMT v2.1 (`nvidia/NV-KERMT-70M-v2-1`), desarrollado por el usuario ilkhamfy. El modelo esta especializado en la prediccion de cuatro propiedades ADMET (absorcion, distribucion, metabolismo, excrecion y toxicidad) relacionadas con el perfil oral de farmacos, un paso critico en el descubrimiento temprano de candidatos. Se entrenaron tanto el codificador como las cabezas FFN especificas por endpoint, por lo que no se trata de un backbone congelado.

El modelo resuelve la necesidad de estimar rapidamente propiedades farmacocineticas clave (absorcion intestinal, permeabilidad de barrera hematoencefalica, sustrato de P-gp y biodisponibilidad oral) a partir de la estructura molecular, sin necesidad de sintetizar o ensayar compuestos. Con aproximadamente 70 millones de parametros y una licencia MIT permisiva, es relevante para equipos de quimioinformatica que necesitan un modelo ligero, entrenable en CPU y facil de integrar en pipelines de cribado virtual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer molecular contrastivo (KERMT v2.1) con cabezas FFN multitarea por endpoint |
| Parametros totales | ~70M (modelo base NV-KERMT-70M-v2-1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de representacion molecular, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de quimica computacional, no linguistico) |
| Licencia | MIT |
| Formato de pesos | No disponible (libreria `kermt`; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo parte del codificador contrastivo KERMT v2.1 de NVIDIA, un transformer de ~70M de parametros disenado para generar representaciones de moleculas. Sobre ese codificador se anaden cabezas FFN multitarea con `ffn_hidden_size 700`, `ffn_num_layers 3`, `ffn_num_task_specific_layers 2` y `ffn_task_specific_hidden_size 400`. Las caracteristicas de entrada se calculan con `rdkit_2d_normalized_onthefly`.

El ajuste fino se realizo con `main.py finetune` de NVIDIA-BioNeMo/KERMT v2.1.0 durante 15 epocas, batch 32, optimizador Adam con tasa de aprendizaje de 1e-4 a 2e-5, y checkpoint seleccionado por AUROC de validacion en la epoca 9. El entrenamiento completo se ejecuto en CPU. Los datos proceden de cuatro endpoints ADMET del conjunto TDC (Therapeutics Data Commons): HIA_Hou, BBB_Martins, Pgp_Broccatelli y Bioavailability_Ma, con particion scaffold 70/10/20, semilla 42 y solapamiento controlado (una molecula excluida para un endpoint se excluye para los cuatro).

## Capacidades

- Prediccion de absorcion intestinal humana (HIA_Hou) a partir de estructura molecular.
- Prediccion de permeabilidad de barrera hematoencefalica (BBB_Martins).
- Prediccion de sustrato de glicoproteina P / eflujo (Pgp_Broccatelli).
- Prediccion de biodisponibilidad oral (Bioavailability_Ma).
- Modelo multitarea: una misma molecula produce las cuatro predicciones simultaneamente.
- Generacion de representaciones moleculares (embeddings) reutilizables para otras tareas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Cribado virtual temprano: filtrar bibliotecas de compuestos por probabilidad de absorcion intestinal y biodisponibilidad oral antes de pasar a sintesis, reduciendo costes experimentales.
- Priorizacion de candidatos para el SNC: usar la prediccion de BBB_Martins para seleccionar moleculas con alta probabilidad de cruzar la barrera hematoencefalica en proyectos de farmacos neurologicos.
- Evaluacion de riesgo de eflujo: emplear Pgp_Broccatelli para descartar compuestos con alta probabilidad de ser sustratos de P-gp y, por tanto, con peor perfil farmacocinetico.
- Enriquecimiento de datasets internos: generar etiquetas ADMET predichas para moleculas no anotadas y usarlas como preentrenamiento o filtro en modelos posteriores.
- Analisis de relaciones estructura-propiedad: extraer embeddings del codificador para agrupar compuestos por perfil ADMET similar y guiar campanas de optimizacion.
- Integracion en pipelines quimioinformaticos: desplegar en CPU dentro de flujos RDKit existentes, ya que el entrenamiento y la inferencia no requieren GPU dedicada.
- Validacion de series quimicas: comparar el perfil ADMET predicho de analogos para decidir que derivados merecen ensayo in vitro.

## Benchmarks y rendimiento

Resultados de AUROC en test retenido (particion scaffold 70/10/20, semilla 42). Para HIA, BBB y biodisponibilidad, mayor es mejor; para Pgp_Broccatelli (eflujo), menor es mejor.

| Endpoint | Este ajuste fino | Backbone congelado + cabeza lineal | Mejor en leaderboard TDC |
|---|---|---|---|
| HIA_Hou | 0.981 | 0.991 | ~0.990 |
| BBB_Martins | 0.913 | 0.854 | ~0.920 |
| Pgp_Broccatelli | 0.936 | 0.909 | ~0.938 |
| Bioavailability_Ma | 0.751 | 0.694 | ~0.748 |
| Media | 0.895 | 0.862 | No disponible |

Nota: estas particiones no coinciden con las splits oficiales del benchmark-group de TDC, por lo que la columna del leaderboard es solo referencia y no una comparacion directa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~70M de parametros, la inferencia en FP32 ocupa del orden de 280 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor entreno en CPU. Cualquier GPU consumer (RTX 3060 o superior) es sobrada.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: libreria `kermt` (NVIDIA-BioNeMo/KERMT v2.1.0) con `descriptastorus` (requiere el paquete `six`). `cuik_molmaker` se importa a nivel de modulo pero sus llamadas estan protegidas, por lo que basta un stub de importacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Notas |
|---|---|---|---|---|
| KERMT oral profile (este) | ~70M | Ajuste fino multitarea ADMET | MIT | Especializado en 4 endpoints TDC |
| nvidia/NV-KERMT-70M-v2-1 | ~70M | Backbone contrastivo molecular | No disponible en la informacion | Modelo base; requiere cabezas para tareas concretas |
| Backbone congelado + cabeza lineal | ~70M | Baseline de comparacion | No aplica | AUROC medio 0.862 frente a 0.895 de este ajuste |
| Mejor leaderboard TDC por endpoint | Variable | Modelos diversos del benchmark | Variable | Referencia por endpoint, no comparable directamente por diferencias de split |

No se dispone de informacion sobre otros ajustes finos comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- El test de HIA_Hou tiene solo 151 moleculas con un 87,7% de positivos, de modo que unas 19 negativas sostienen la metrica; el 0.981 debe considerarse ruidoso.
- Bioavailability_Ma es el endpoint mas debil tanto en este ajuste como en los leaderboards publicos.
- Las particiones no son las oficiales de TDC, por lo que los resultados no son directamente comparables con el leaderboard.
- La inferencia requiere el codigo fuente de KERMT v2.1.0 y dependencias adicionales (`descriptastorus`, `six`, stub para `cuik_molmaker`).
- Al ser un modelo de quimica computacional, no ofrece capacidades de lenguaje, vision ni agentes.
- No se han documentado sesgos especificos, pero los modelos ADMET pueden degradarse fuera de la distribucion quimica de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, aunque conviene verificar los terminos del modelo base NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/ilkhamfy/kermt-oral-profile
- Modelo base: https://huggingface.co/nvidia/NV-KERMT-70M-v2-1
- Repositorio de codigo referenciado en la model card: NVIDIA-BioNeMo/KERMT v2.1.0 (no se proporciona URL directa en la informacion disponible)
