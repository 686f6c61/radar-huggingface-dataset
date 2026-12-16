# Kai9987kai/SONAPSE-SUPERMIX-PRINCIPIA

## Resumen

SONAPSE-SUPERMIX-PRINCIPIA es un artefacto de investigación publicado por el usuario Kai9987kai en Hugging Face, orientado a neurociencia computacional y despliegue en dispositivos de borde. No es un modelo de lenguaje: se trata de un conjunto de políticas para un entorno GridWorld parcialmente observable de 13×13, con 55 dimensiones de sensores egocéntricos, 4 acciones discretas, horizonte de 60 pasos y 5 recursos. La familia incluye cuatro variantes de tamaño decreciente: EDGE (1,10 MB en FP32), MICRO (70.544 B), PICO (17.612 B, INT4) y NANO (4.108 B, INT4).

El interés técnico reside en su enfoque de sistemas dinámicos: redes de atractores, osciladores de Kuramoto, plasticidad homeostática y calibración epistémica, empaquetados en un formato propietario `.prnc` y acompañados de un runtime en C99 con paridad verificada frente a la implementación en PyTorch/NumPy. El repositorio ocupa 0,0 GB y no contiene pesos en safetensors ni GGUF, sino artefactos binarios propios.

Es relevante como referencia metodológica para experimentos de cuantización extrema y ejecución local en CPU, no como componente listo para producción. El propio autor advierte que el entrenamiento con 96 episodios produce un ajuste insuficiente del POMDP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de atractores con osciladores de Kuramoto y plasticidad homeostática (sistema dinámico, no transformer) |
| Parametros totales | No disponible en número de parámetros; tamaños de artefacto: EDGE 1.148.852 B (FP32) / 547.008 B (INT8), MICRO 70.544 B, PICO 17.612 B, NANO 4.108 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto textual; horizonte de episodio de 60 pasos en GridWorld 13×13 |
| Tipos de cuantizacion | FP32, INT8 (EDGE), INT4 (PICO y NANO) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.prnc` (formato binario propio); runtime de referencia en C99 y ejecución en PyTorch/NumPy |

## Arquitectura y entrenamiento

La arquitectura combina redes de atractores, osciladores de Kuramoto acoplados, plasticidad homeostática y un mecanismo de calibración epistémica. El estado del sistema se describe en la model card con cuatro categorías de memoria: pesos residentes, estado más kernel, carga trazada en pico y latencia por paso. No se especifica el número de capas, unidades ni dimensión de estado interno, por lo que los detalles estructurales quedan en "no disponible".

El entrenamiento se realizó sobre 96 episodios procedurales generados en el rango `TRAIN0` ([0, 1M)) más una ronda batcheada de DAgger etiquetada por un `MapperExpert` no privilegiado, sin fuga de oráculo. No se reporta uso de RLHF ni DPO, algo coherente con un entorno de control discreto. La innovación destacable es la cuantización agresiva hasta INT4 con paridad de acciones verificada frente al runtime C99: 12/12 acciones idénticas y diferencia máxima de logit de 8,94×10⁻⁸ (EDGE INT8), 1,19×10⁻⁷ (EDGE FP32) y 1,34×10⁻⁷ (PICO INT4).

## Capacidades

- Navegación en GridWorld 13×13 parcialmente observable con sensor egocéntrico de 55 dimensiones.
- Selección de 4 acciones discretas con horizonte de 60 pasos y gestión de 5 recursos.
- Inferencia local en CPU con latencias sub-milisegundo (0,906 ms en EDGE FP32, 0,143 ms en NANO).
- Ejecución con runtime C99 independiente (`runtime/c99/principia_cli.exe`) con paridad numérica verificada.
- Cuantización INT8 e INT4 con dequantización a FP32 en tiempo de ejecución.
- Modo destilado en tres niveles (MICRO, PICO, NANO) para explorar la frontera de colapso por tamaño.
- Capacidades de tool calling, agentes multi-paso, visión, audio, razonamiento y multilingüismo: no disponibles (fuera del alcance del modelo).

## Casos de uso

- Investigación en sistemas dinámicos aplicados a control: el modelo sirve como banco de pruebas reproducible para estudiar cómo redes de atractores y osciladores de Kuramoto resuelven tareas de navegación parcialmente observable, con métricas de éxito publicadas por semilla.
- Estudio de cuantización extrema: la familia EDGE/MICRO/PICO/NANO permite trazar la curva de degradación entre 1,10 MB en FP32 y 4 KB en INT4, identificando el punto de colapso (NANO, 0,0% de éxito).
- Validación de paridad entre runtimes: el CLI en C99 con diferencias de logit del orden de 10⁻⁷ es útil para verificar pipelines de portado de inferencia a entornos embebidos sin GPU.
- Experimentos de calibración epistémica: el mecanismo de calibración del modelo puede evaluarse en tareas de decisión secuencial donde la incertidumbre del agente debe ser explícita.
- Benchmarking de latencia en ARM64: las mediciones en Windows 11 ARM64 con Python 3.12.10 y NumPy sirven como referencia para comparar alternativas de runtime en CPU local.
- Docencia en neurociencia computacional: los artefactos pequeños (MICRO, PICO) caben en memoria de 43 KB a 148 KB y permiten demostraciones interactivas de plasticidad homeostática y dinámica de atractores en un portátil.

## Benchmarks y rendimiento

| Modelo | Bytes del artefacto | RAM residente de pesos | RAM de estado + kernel | RAM pico trazada | Latencia por paso | Éxito en TEST0 bloqueado |
|---|---:|---:|---:|---:|---:|---:|
| EDGE FP32 | 1.148.852 B | 1.146.268 B | 335.232 B | 3.815.491 B | 0,906 ms | 14,2% ± 3,4% (5 semillas) |
| EDGE INT8 | 547.008 B | 1.146.268 B (dequant. FP32) | 335.232 B | 3.817.187 B | 1,106 ms | Paridad C99 100% |
| MICRO | 70.544 B | 148.636 B | 38.016 B | 459.668 B | 0,947 ms | 18,8% (semilla destilada 11) |
| PICO INT4 | 17.612 B | 43.416 B | 9.600 B | 142.864 B | 0,523 ms | 27,1% (semilla destilada 11) |
| NANO INT4 | 4.108 B | 6.224 B | 1.152 B | 29.370 B | 0,143 ms | 0,0% (frontera de colapso) |

Referencias del autor: `MapperExpert` alcanza 47,9% y `matched_mlp` 19,2% en el mismo entorno. Las mediciones se obtuvieron con `tools/benchmark_runtime.py` en Windows 11 ARM64, Python 3.12.10 y runtime NumPy. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU con menos de 4 MB de RAM pico en la variante EDGE y menos de 30 KB en NANO.
- GPU recomendadas: no disponibles; no se reporta soporte GPU en la model card.
- Cabe en cualquier GPU consumer y en microcontroladores con al menos 30 KB de RAM libre para NANO.
- Opciones de despliegue: runtime C99 (`runtime/c99/principia_cli.exe`) y ejecución en Python con PyTorch/NumPy; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque el formato `.prnc` no es compatible con esos motores.
- Latencia y throughput estimados: 0,906 ms/paso en EDGE FP32, 0,523 ms/paso en PICO INT4 y 0,143 ms/paso en NANO, medidos en ARM64; throughput máximo no reportado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SONAPSE-SUPERMIX-PRINCIPIA (PICO) | Sistema dinámico de atractores | 17.612 B | 60 pasos | 27,1% éxito en TEST0 | MIT | Hugging Face, runtime C99 |
| MapperExpert (referencia del autor) | Experto no privilegiado | No disponible | 60 pasos | 47,9% éxito | No disponible | Referencia interna |
| matched_mlp (referencia del autor) | MLP emparejado | No disponible | 60 pasos | 19,2% éxito | No disponible | Referencia interna |

No se dispone de comparativas con modelos de lenguaje ni con otros artefactos de neurociencia computacional en la información proporcionada. Las únicas alternativas cuantificadas son las dos líneas base del propio autor.

## Limitaciones y advertencias

- Ajuste insuficiente: 96 episodios de entrenamiento dejan el rendimiento por debajo del experto de referencia (14,2% en EDGE FP32 frente a 47,9% de `MapperExpert`).
- Colapso por tamaño: la variante NANO (4.108 B, INT4) obtiene 0,0% de éxito, lo que marca una frontera práctica de cuantización.
- Dominio restringido: solo resuelve GridWorld 13×13 parcialmente observable; no es un modelo de lenguaje ni un sistema de propósito general.
- No apto para robótica de seguridad crítica ni navegación autónoma, según la propia model card.
- Formato propietario `.prnc`: requiere el runtime C99 o la implementación en PyTorch/NumPy del autor; no hay compatibilidad con ecosistemas estándar de inferencia.
- Sin datos de idiomas, sesgos ni alucinación porque el modelo no genera texto; estas categorías no aplican.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el estado de madurez del artefacto (0 descargas, 0 likes, creado en diciembre de 2026) desaconseja su uso en producción sin validación propia.
- No se reportan semillas múltiples para MICRO, PICO y NANO, solo para EDGE FP32, por lo que la varianza de las variantes destiladas es desconocida.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-PRINCIPIA
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
