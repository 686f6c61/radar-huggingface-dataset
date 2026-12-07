# Kaixiangshu/Llama-3.1-8B-CLB

## Resumen

Llama 3.1 8B CLB es un artefacto de interpretabilidad mecanística construido sobre el modelo base meta-llama/Llama-3.1-8B, publicado por Kaixiang Shu. No es un modelo de lenguaje generativo en el sentido habitual: el repositorio contiene dos tablas de direcciones indexadas por palabra (word-indexed direction tables) y una columna vertebral lineal ajustada (fitted linear backbone) que representan direcciones léxicas contrafactuales en el espacio de activaciones del transformer subyacente. El objetivo es permitir la manipulación y el análisis de representaciones léxicas internas del modelo de forma controlada.

El artefacto se distribuye bajo la librería `counterfactual-lexical-basis` y ofrece presets predefinidos (paper-8x) que seleccionan capas concretas (2, 10, 20, 30) y tipos de referencia (adjacent o input), con 16 donantes de sí mismo y 16 de contexto. Cada capa se descarga de forma independiente, incluyendo solo su catálogo, configuración, vocabulario y fichero de tensores. El repositorio ocupa 6,1 GB e incluye, de forma opcional, fragmentos de reproducción con muestras congeladas del dataset FineWeb-Edu.

La relevancia de este lanzamiento es acotada pero específica: sirve a investigadores en interpretabilidad mecanística que necesiten reproducir o extender análisis de direcciones léxicas contrafactuales sobre Llama 3.1 8B, sin tener que reajustar las tablas desde cero. No está pensado para inferencia generativa, despliegue en producción ni tareas de NLP convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de interpretabilidad sobre transformer decoder-only (Llama 3.1 8B); tablas de direcciones léxicas y backbone lineal |
| Parametros totales | No disponible (el artefacto no es un modelo generativo; el base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la del base, no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos en FP32 para tablas de direcciones y FP64 para el backbone) |
| Idiomas soportados | No disponible |
| Licencia | clb-with-llama-3-1-terms (Apache 2.0 para las contribuciones del autor + Llama 3.1 Community License para materiales derivados) |
| Formato de pesos | safetensors (tablas de direcciones en FP32, backbone en FP64) |

## Arquitectura y entrenamiento

El artefacto se compone de dos elementos: tablas de direcciones indexadas por palabra y un backbone lineal ajustado. Las tablas preservan valores archivados en FP32 y los parámetros del backbone en FP64. Los presets publicados (`paper-8x`) cubren las capas 2, 10, 20 y 30 (numeración uno-based, tras el bloque y antes de la normalización final) con referencia `adjacent`, más una configuración adicional con referencia `input` en la capa 30. Cada preset emplea 16 donantes de sí mismo y 16 de contexto.

El ajuste se realizó sobre pasajes muestreados y tokenizados de HuggingFaceFW/fineweb-edu, concretamente del crawl `CC-MAIN-2013-20`. Los fragmentos de reproducción (`reproduction/`) contienen las muestras congeladas de entrenamiento para reconstruir los diccionarios. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplica, al no ser un modelo generativo ajustado).

## Capacidades

- Extracción de direcciones léxicas contrafactuales en capas específicas del transformer Llama 3.1 8B.
- Selección configurable de preset, capa y tipo de referencia (adjacent o input).
- Carga selectiva por capa: solo se descarga el catálogo, configuración, vocabulario y tensores de la capa elegida.
- Reconstrucción de diccionarios a partir de los fragmentos de reproducción congelados.
- Análisis de representaciones internas con valores preservados en FP32/FP64.
- No soporta generación de texto, tool calling, agentes, visión ni audio por sí mismo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad mecanística: permite analizar cómo se codifican direcciones léxicas en capas concretas de Llama 3.1 8B sin reajustar las tablas, usando los presets `paper-8x` publicados.
- Reproducción de experimentos: los fragmentos `reproduction/` permiten reconstruir los diccionarios y verificar resultados de un paper con muestras congeladas de FineWeb-Edu.
- Auditoría de sesgos léxicos: las direcciones contrafactuales facilitan estudiar asociaciones léxicas y su localización por capa.
- Análisis de activaciones por capa: comparar el comportamiento entre las capas 2, 10, 20 y 30 para trazar la evolución de representaciones léxicas.
- Desarrollo de métodos de edición de representaciones: el backbone lineal ajustado sirve como base para experimentos de intervención sobre activaciones.
- Docencia y formación: material reproducible para cursos de interpretabilidad con un modelo abierto de 8B y datos públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artefacto no es un modelo generativo y la model card no incluye métricas de rendimiento downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo generativo; el artefacto completo ocupa 6,1 GB en disco.
- Al cargar una sola capa se descargan únicamente su catálogo, configuración, vocabulario y tensores, reduciendo el consumo respecto al repositorio completo.
- GPU recomendadas: no disponible; el análisis se realiza sobre activaciones del modelo base Llama 3.1 8B, que requiere hardware capaz de ejecutarlo (p. ej. A100, H100 o RTX 4090 con cuantización).
- Cabe en GPU consumer: el artefacto en sí sí; el modelo base para generar activaciones, con cuantización.
- Opciones de despliegue: la librería `counterfactual-lexical-basis` (`CLB.from_pretrained`); no aplica vLLM, llama.cpp, Ollama ni TGI para el artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos de interpretabilidad comparables publicados con la misma metodología (tablas de direcciones léxicas contrafactuales) sobre Llama 3.1 8B.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para tareas de NLP, chat, código ni agentes.
- Solo cubre las capas y presets publicados (2, 10, 20, 30 con referencia adjacent; 30 con input); no hay cobertura de otras capas o modelos.
- Los datos de entrenamiento provienen de un único crawl (`CC-MAIN-2013-20`) de FineWeb-Edu, lo que puede introducir sesgos de dominio y temporalidad.
- Las páginas originales de Common Crawl pueden tener sus propios términos de uso.
- Licencia mixta: Apache 2.0 para las contribuciones del autor, pero los materiales derivados de Llama 3.1 quedan sujetos a la Llama 3.1 Community License y su Acceptable Use Policy; verificar compatibilidad antes de uso comercial.
- Idiomas soportados no documentados.
- Riesgo de alucinación: no aplica directamente, al no generar texto; cualquier interpretación de las direcciones debe validarse empíricamente.
- Requiere fijar un `revision=` del commit de Hub al citar resultados para garantizar reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kaixiangshu/Llama-3.1-8B-CLB
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B/tree/d04e592bb4f6aa9cfee91e2e20afa771667e1d4b
- Dataset FineWeb-Edu (data card fijada): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- ODC-By 1.0: https://opendatacommons.org/licenses/by/1-0/
- Términos de Common Crawl: https://commoncrawl.org/terms-of-use
