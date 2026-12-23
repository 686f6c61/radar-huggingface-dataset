# aijiag/MinerU2.5-Flash-0.8B

## Resumen

MinerU2.5-Flash-0.8B es un modelo de análisis de documentos (document parsing) desarrollado por aijiag, construido sobre la arquitectura Qwen3.5-0.8B con atención lineal híbrida. Su propósito es convertir documentos (PDF, páginas escaneadas) en Markdown estructurado mediante OCR y visión, manteniendo el mismo protocolo de salida que MinerU2.5-Pro para que los usuarios existentes puedan migrar cambiando únicamente la ruta del modelo.

El modelo destaca por su orientación al rendimiento: con 0,85B de parámetros (frente a los 1,2B del modelo oficial MinerU2.5-Pro), alcanza hasta 1,73× más velocidad en la misma GPU mientras conserva una puntuación OmniDocBench de 95,41 (frente a 95,72 del oficial). Está entrenado con el mismo pipeline y datos de MinerU, con 24 capas (18 de atención lineal y 6 de atención completa), y soporta los idiomas chino e inglés bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (híbrida con atención lineal: 24 capas, 18 de atención lineal y 6 de atención completa) |
| Parametros totales | 852.985.920 (0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de checkpoint transformers 5.x) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5, una variante híbrida de transformer que combina 18 capas de atención lineal con 6 capas de atención completa, lo que reduce el coste computacional frente a la atención completa tradicional (Qwen2-VL) del modelo oficial. El checkpoint usa el nuevo formato de transformers 5.x y requiere `vllm >= 0.24.0` para el despacho de la atención lineal de Qwen3.5.

El entrenamiento se realizó de extremo a extremo con el mismo pipeline y datos de MinerU, concretamente la etapa de SFT stage-2 del data engine de MinerU. Mantiene el mismo tokenizador, tokens especiales y protocolo de salida que MinerU2.5-Pro. El presupuesto de píxeles entrenado es `min_pixels=16384` y `max_pixels=2097152`, con tamaño de layout de 1184×1184 y `min_image_edge=32`.

## Capacidades

- Análisis de documentos: conversión de PDF y páginas escaneadas a Markdown estructurado.
- OCR multilingüe en chino e inglés.
- Extracción de fórmulas matemáticas (evaluado con CDM en OmniDocBench).
- Extracción y reconstrucción de tablas (evaluado con TEDS y TEDS-S).
- Detección de orden de lectura (read order).
- Procesamiento image-text-to-text mediante pipeline de visión.
- Integración con `mineru-vl-utils` y vLLM mediante logits processors específicos de MinerU.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Digitalización masiva de archivos PDF: el modelo convierte páginas escaneadas a Markdown manteniendo estructura de tablas y fórmulas, adecuado para pipelines de ingesta documental a gran escala gracias a su throughput de hasta 4,27 páginas/s.
- Migración directa desde MinerU2.5-Pro: los usuarios existentes pueden sustituir el modelo cambiando solo la ruta, sin modificar el código de integración ni el formato de salida.
- Procesamiento de documentación científica: la extracción de fórmulas (CDM 96,96) y tablas (TEDS 92,82) lo hace útil para convertir artículos arXiv o papers técnicos a Markdown.
- Servicio de OCR en producción con requisitos de latencia: al ser un modelo de 0,85B, cabe en GPUs de consumo y permite despliegue con vLLM para atender solicitudes concurrentes.
- Extracción de tablas financieras o administrativas: la puntuación TEDS-S de 95,67 indica buena reconstrucción de estructura de tablas, útil en digitalización de informes y facturas.
- Pipeline de RAG documental: la salida Markdown estructurada con orden de lectura correcto (Read Order Edit 0,1223) facilita la fragmentación y indexación posterior para sistemas de recuperación.

## Benchmarks y rendimiento

Resultados en OmniDocBench v1.6_full (1.651 páginas originales):

| Metrica | MinerU2.5-Pro oficial | Este modelo |
|---|---:|---:|
| Overall ↑ | 95,72 | 95,41 |
| Text Edit ↓ | 0,036 | 0,0355 |
| Formula CDM ↑ | 97,15 | 96,96 |
| Table TEDS ↑ | 93,62 | 92,82 |
| Table TEDS-S ↑ | 96,01 | 95,67 |
| Read Order Edit ↓ | 0,123 | 0,1223 |

Rendimiento medido en una NVIDIA A100-SXM4-80GB con vLLM 0.24.0 y `mineru-vl-utils` 2.0.0:

| Configuracion | paginas/s | vs. oficial | tok/s totales |
|---|---:|---:|---:|
| MinerU2.5-Pro oficial + vLLM 0.24 | 2,47 | 1,00× | 17.334 |
| Este modelo + vLLM 0.24 (instancia unica) | 3,45 | 1,40× | 20.237 |
| Este modelo + vLLM 0.24 (2 instancias / misma GPU) | 4,27 | 1,73× | 25.084 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 0,85B de parámetros y el repo ocupa 3,4 GB, por lo que en fp16 rondaría unos 1,7 GB de pesos más overhead de activaciones y visión.
- GPU de referencia en benchmarks: NVIDIA A100-SXM4-80GB.
- Cabe en GPU de consumo: sí, por tamaño (0,85B), aunque no se especifican modelos concretos validados.
- Despliegue: vLLM >= 0.24.0 (obligatorio para la atención lineal de Qwen3.5), con `mineru-vl-utils >= 2.0.0` y `transformers >= 5.0`.
- Throughput: 3,45 páginas/s con una instancia y 4,27 páginas/s con dos instancias en la misma GPU (cada una con `gpu_memory_utilization=0.40`), en A100-80GB.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | OmniDocBench Overall | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| MinerU2.5-Flash-0.8B (este) | 0,85B | Qwen3.5 (atención lineal híbrida) | no disponible | 95,41 | Apache 2.0 | Hugging Face |
| MinerU2.5-Pro-2605-1.2B | 1,2B | Qwen2-VL (atención completa) | no disponible | 95,72 | no disponible | Hugging Face (opendatalab) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se declara soporte para otros idiomas.
- Riesgo de alucinación en OCR sobre documentos de baja calidad o dominios no cubiertos por los datos de entrenamiento de MinerU.
- Requiere `vllm >= 0.24.0` y `transformers >= 5.0`; el checkpoint no es compatible con versiones anteriores (formato transformers 5.x).
- Es imprescindible pasar explícitamente los parámetros de píxeles (`min_pixels=16384`, `max_pixels=2097152`) y de layout (1184×1184, `min_image_edge=32`), que difieren de los valores por defecto de qwen2-vl.
- La puntuación de tablas (TEDS 92,82) es ligeramente inferior a la del modelo oficial (93,62), por lo que en documentos con tablas complejas puede haber pérdida de precisión.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del pipeline MinerU subyacente.
- El modelo tiene pocas descargas (61) y likes (1), lo que indica adopción temprana y menor validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aijiag/MinerU2.5-Flash-0.8B
- Modelo oficial de referencia: https://huggingface.co/opendatalab/MinerU2.5-Pro-2605-1.2B
- Paper (arXiv): https://arxiv.org/abs/2604.04771
