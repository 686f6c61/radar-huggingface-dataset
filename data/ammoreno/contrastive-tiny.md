# ammoreno/contrastive-tiny

## Resumen

`ammoreno/contrastive-tiny` es un repositorio experimental publicado por el usuario ammoreno en Hugging Face que contiene una implementación propia de MoCo v3 (Momentum Contrast v3) orientada a aprendizaje contrastivo. No se trata de un modelo de lenguaje entrenado, sino de un esqueleto de código (`train.py`) acompañado de una configuración de arquitectura (`config.json`), una receta de entrenamiento por defecto (`training_args.json`) y un checkpoint de inicialización (`model.safetensors`) destinado únicamente a pruebas de humo.

El modelo declara una escala "base" con atención multi-query, fusión por co-atención, activación approx GELU y normalización RMSNorm. El recuento real de parámetros del checkpoint safetensors es de solo 16.576 parámetros, lo que confirma que se trata de un artefacto de inicialización mínimo y no de un modelo funcional a escala. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint no ha sido entrenado ni auditado.

Su relevancia es, por tanto, la de un punto de partida reproducible para experimentar con arquitecturas contrastivas: permite inspeccionar cambios de arquitectura antes de lanzar un entrenamiento completo. No debe confundirse con un modelo listo para producción ni con un encoder visual preentrenado al uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoCo v3 (momentum contrast), atención multi-query, fusión co-atención |
| Parametros totales | 16.576 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (checkpoint de inicialización); código PyTorch en `train.py` |
| Escala declarada | base |
| Activación | approx GELU |
| Normalización | RMSNorm |
| Optimizador por defecto | NovoGrad |
| Schedule por defecto | polynomial |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el paradigma de MoCo v3, un método de aprendizaje autosupervisado contrastivo que combina una red "query" y una red "key" actualizada por momentum, con una cabeza de proyección y una pérdida de tipo InfoNCE. En esta implementación concreta se añaden dos decisiones destacables: atención multi-query (varias cabezas de query comparten un único conjunto de claves y valores, lo que reduce memoria y coste de atención) y fusión mediante co-atención, un mecanismo habitual en modelos multimodales para cruzar información entre dos ramas.

No hay datos de entrenamiento disponibles: la model card no indica número de tokens, composición del dataset, ni si se aplicó RLHF, DPO o cualquier otra fase de alineamiento. De hecho, el checkpoint `model.safetensors` se describe como inicialización válida para pruebas de humo, no como resultado de un entrenamiento. La receta por defecto (NovoGrad con schedule polinómico) se presenta como valores de arranque, no como evidencia de una ejecución completada. No se documentan innovaciones adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- No es un modelo generativo de texto: no se documenta generación de lenguaje, razonamiento, código ni matemáticas.
- Su propósito declarado es el aprendizaje de representaciones contrastivas (embeddings) mediante MoCo v3.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. La co-atención sugiere un diseño potencialmente multimodal, pero no se aporta ninguna confirmación ni evaluación.
- Incluye un punto de entrada ejecutable (`python train.py --help`) para inspeccionar y lanzar experimentos.

## Casos de uso

- Pruebas de humo de arquitectura: cargar `model.safetensors` y ejecutar `train.py` para verificar que el grafo computacional y las formas de tensores son coherentes antes de invertir en un entrenamiento real.
- Investigación en aprendizaje contrastivo: usar el repositorio como base reproducible para comparar variantes de MoCo v3 (multi-query attention, co-atención, RMSNorm) frente a un baseline de igual capacidad.
- Docencia y formación: servir como ejemplo mínimo y legible de una implementación contrastiva con configuración externa en JSON, útil para explicar el flujo query/key/momentum.
- Prototipado de encoders de representaciones: adaptar el código para tareas de similitud o recuperación sobre dominios propios, siempre partiendo de un reentrenamiento completo.
- Benchmarking metodológico: emplear la guía de evaluación de la model card (conjunto held-out específico de la tarea, métrica reportada en al menos tres semillas, baseline de capacidad equivalente) para diseñar comparaciones rigurosas.
- Integración en pipelines de investigación: al ser código Python con pesos safetensors, se puede envolver en un adaptador explícito para APIs genéricas de carga, tal y como advierte la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se reclama ninguna puntuación y que el checkpoint no ha sido entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 16.576 parámetros el checkpoint ocupa unos pocos kilobytes y cabe en cualquier dispositivo, incluida CPU.
- GPU recomendadas: no aplica para el checkpoint de inicialización; para un entrenamiento real de escala "base" haría falta una GPU con memoria suficiente, pero no se especifica.
- Cabe en GPU de consumo: sí, el checkpoint de inicialización cabe en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el artefacto principal es `train.py` ejecutado con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables (por ejemplo, otros encoders contrastivos tipo MoCo v3, SimCLR o DINO) que permitan una comparación rigurosa. Cualquier comparación numérica sería inventada.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: es una inicialización para pruebas de humo, no un modelo funcional.
- No ha sido auditado para robustez, equidad ni transferencia de dominio.
- No se reclama ninguna métrica de rendimiento; cualquier uso en producción carece de base empírica.
- Sesgos conocidos: no documentados, pero al no haber entrenamiento no se pueden evaluar.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de interpretar erróneamente sus salidas como representaciones válidas.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y conservación del aviso de copyright; la model card advierte de revisar por separado los términos de los datos de origen si se usan datasets externos.
- Es una implementación personalizada: las APIs genéricas de carga automática requieren un adaptador explícito.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto aquí incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ammoreno/contrastive-tiny
- Repositorio de código incluido en el propio repo: `train.py`, `config.json`, `training_args.json`, `model.safetensors`
- Paper de referencia de MoCo v3 (no enlazado en la información proporcionada): no disponible
- Blog, demo o repositorio externo: no disponible
