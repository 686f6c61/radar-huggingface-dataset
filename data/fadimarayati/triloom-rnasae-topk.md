# fadimarayati/triloom-rnasae-topk

## Resumen

Triloom RNASAE TopK es un autoencoder disperso (sparse autoencoder, SAE) de tipo TopK entrenado sobre las activaciones del flujo residual (post-RMSNorm) de un transformer de ARN bidireccional con RoPE y SwiGLU. Lo desarrolla el usuario fadimarayati dentro del proyecto Triloom Bio, orientado a interpretabilidad mecanística y control de activaciones (activation steering) en modelos biológicos. El SAE mapea activaciones de dimensión de entrada 96 a un espacio sobredimensionado de 384 características (factor 4x) con una dispersión fija de k=12 latentes activas por token, alcanzando un R² de 0,9930 en reconstrucción.

Su relevancia radica en que proporciona una herramienta lista para usar con la librería `transformers` (con código personalizado) para diseccionar y manipular las representaciones internas de un modelo de ARN, algo poco habitual en el ecosistema abierto. El repositorio incluye además el backbone de ARN bajo `rna_backbone/` y publica resultados de steering causal sobre cuartetos de prueba, lo que permite evaluar la fidelidad de las características descubiertas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK (SAE) sobre activaciones residuales de transformer de ARN |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del backbone de ARN incluido en `rna_backbone/`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de dominio biológico, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

Dimensiones declaradas en la model card: `d_in=96 -> d_sae=384`, con `k=12` latentes activas por token.

## Arquitectura y entrenamiento

El componente principal es un autoencoder disperso TopK con geometría de decodificador de norma unitaria, proyección ortogonal de gradientes radiales y reactivación de latentes muertas mediante AuxK. Se entrenó sobre activaciones del flujo residual tras RMSNorm de un transformer de ARN bidireccional con RoPE y SwiGLU, cuyo backbone se incluye en el repositorio bajo `rna_backbone/`. La dispersión se fija en L0 = 12,0 con una reconstrucción de R² = 0,9930 y un factor de sobredimensión de 4x (384 características frente a 96 dimensiones de entrada).

La model card documenta una evaluación de steering causal sobre 20 cuartetos del conjunto `Triloom RNAdversary`, comparando condiciones de intervención (baseline sin parchear, parche de reconstrucción del SAE, ablación de 2 latentes de estructura descubiertas y supresión de atajo más amplificación de estructura con 10 latentes). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Extracción de características dispersas de activaciones residuales de un transformer de ARN (pipeline `feature-extraction`).
- Reconstrucción fiel de activaciones con R² = 0,9930 y dispersión controlada (k=12).
- Descubrimiento de latentes interpretables asociadas a estructura de ARN (latentes de estructura y de atajo según la evaluación causal).
- Steering causal de activaciones: ablación, supresión y amplificación de latentes concretas para modular el comportamiento del backbone.
- Reactivación de latentes muertas mediante AuxK durante el entrenamiento.
- Integración nativa con `transformers` mediante código personalizado (`triloom_rnasae.RNASparseAutoencoder`).
- No es un modelo de generación de texto ni de lenguaje natural: no se documentan capacidades multilingües, tool calling ni razonamiento multi-paso.

## Casos de uso

- Interpretabilidad mecanística de modelos de ARN: descomponer las activaciones residuales del backbone en 384 características dispersas para identificar qué latentes se activan ante motivos estructurales concretos (tallos, apareamientos, patrones epistáticos).
- Steering causal en investigación biológica: usar la ablación o amplificación de latentes para comprobar si una característica descubierta tiene efecto causal sobre la predicción del backbone, tal como se hace en la tabla de cuartetos RNAdversary.
- Auditoría de atajos (shortcut detection): la métrica SRI (Shortcut Reliance Index) permite cuantificar si el backbone depende de señales espurias y si el SAE ayuda a reducirlas.
- Construcción de atlas de características: poblar el Feature Atlas (`fadimarayati/triloom-rnasae-feature-atlas`) con descripciones de latentes para reutilización por otros investigadores.
- Exploración interactiva: servir el SAE en el Space `fadimarayati/triloom-rnasae-explorer` para que terceros inspeccionen activaciones y latentes sin montar infraestructura propia.
- Validación de fidelidad de SAE: emplear el parche de reconstrucción del SAE como prueba de fidelidad (faithfulness) frente al backbone sin parchear en experimentos controlados.
- Base para experimentos de activation steering en pipelines de biología computacional: integrar el SAE en cuadernos de análisis para modificar representaciones antes de la cabeza de salida del backbone.

## Benchmarks y rendimiento

| Condición de intervención | Epistatic Rescue | Stem Rescue | Rescue Margin | Shortcut Reliance (SRI ↓) | Eulerian Sensitivity (ESR ↑) |
|---|---:|---:|---:|---:|---:|
| Backbone sin parchear (baseline) | 55,0% | 60,0% | -0,003 | 0,800 | 0,365 |
| Parche de reconstrucción del SAE (fidelidad) | 55,0% | 60,0% | -0,003 | 0,800 | 0,363 |
| Ablación de 2 latentes de estructura | 40,0% | 46,7% | -0,024 | 0,792 | 0,320 |
| Supresión de atajo + amplificación de estructura (10 latentes) | 55,0% | 66,7% | +0,027 | 0,795 | 0,373 |

Métrica de reconstrucción del SAE: R² = 0,9930 con L0 = 12,0 y `d_sae = 384` (4x sobre `d_in = 96`).

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ya que el modelo no es de lenguaje natural.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB y el recuento de parámetros no está verificado; no se infiere a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers` con código personalizado (`RNASparseAutoencoder.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de SAE TopK entrenados sobre transformers de ARN. Como referencia general de la categoría, existirían SAE de modelos de lenguaje (por ejemplo, los publicados por Anthropic o EleutherAI), pero no se dispone de datos en esta búsqueda para establecer una comparativa cuantitativa. Por tanto: no disponible.

## Limitaciones y advertencias

- Modelo de dominio específico (biología/ARN): no debe esperarse comportamiento de modelo de lenguaje; los idiomas soportados figuran como no disponibles.
- El recuento de parámetros no está verificado y el tamaño del repositorio es 0,0 GB; conviene inspeccionar los pesos antes de asumir requisitos de memoria.
- Requiere código personalizado (`trust_remote_code` en `transformers`) para cargar la clase `RNASparseAutoencoder`, lo que implica revisar el código antes de ejecutarlo en producción.
- Las métricas de steering provienen de 20 cuartetos de un conjunto propio (RNAdversary); el tamaño muestral es reducido y no se documenta validación externa.
- No se documentan sesgos, tasas de alucinación ni restricciones de uso comercial más allá de la licencia MIT.
- Algunas métricas empeoran bajo ablación (Epistatic Rescue baja de 55,0% a 40,0% y ESR de 0,365 a 0,320), lo que indica que las latentes de estructura pueden tener efectos no triviales que deben validarse por caso.
- No se dispone de información sobre cuantización, contexto máximo ni latencia, por lo que no es posible garantizar su viabilidad en despliegues de producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fadimarayati/triloom-rnasae-topk
- Código: https://github.com/Fadimarayati/triloom-rnasae
- Feature Atlas (dataset): https://huggingface.co/datasets/fadimarayati/triloom-rnasae-feature-atlas
- Space interactivo: https://huggingface.co/spaces/fadimarayati/triloom-rnasae-explorer
