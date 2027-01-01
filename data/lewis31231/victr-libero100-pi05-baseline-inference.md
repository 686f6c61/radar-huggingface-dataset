# Lewis31231/victr-libero100-pi05-baseline-inference

## Resumen

VICTR LIBERO-100 — pi0.5 non-ICL baseline es un checkpoint de inferencia para robótica publicado por el usuario Lewis31231, asociado al proyecto VICTR (arXiv:2611.08698). Se trata de una política de manipulación entrenada sobre el conjunto de tareas LIBERO-100, configurada como baseline "non-ICL" (sin aprendizaje en contexto) del modelo pi0.5, y se distribuye específicamente para reproducir la Tabla III del artículo de VICTR.

El paquete contiene únicamente los pesos finetuneados (`params/`), los activos de normalización (`assets/`) y los metadatos del checkpoint Orbax, sin estado de optimizador ni de entrenamiento reanudable. No requiere un checkpoint base de pi0.5 separado para la inferencia y opera con un horizonte de acción de 10 pasos. El repositorio ocupa 12,4 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de evaluación reproducible para investigación en robótica manipulativa, con instrucciones precisas de partición de tareas (70/30) y de demostraciones de consulta/contexto (40/10) en la rama `IC-VFE` del repositorio `ai4ce/VICTR`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de robótica basada en pi0.5 (detalles de arquitectura interna no disponibles en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (horizonte de acción: 10 pasos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo orientado a robótica, no a texto) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint Orbax (directorio `params/` con metadatos de checkpoint); inventario en `FILES.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que es una política derivada de pi0.5, configurada con el identificador `pi05_libero100_seed123` y el checkpoint `9999`, y que se emplea como baseline non-ICL en la Tabla III del artículo VICTR. El horizonte de acción es de 10 pasos.

El entrenamiento se realizó sobre tareas de LIBERO-100 con una partición concreta de tareas (70/30) y de demostraciones de consulta/contexto (40/10), según la guía de evaluación del repositorio. No se especifican en la información proporcionada el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El resultado registrado en la Tabla III es de 567 rollouts exitosos sobre 1.500.

## Capacidades

- Generación de acciones de manipulación robótica en el entorno LIBERO-100 (política de control, no generación de texto).
- Ejecución de rollouts de evaluación con horizonte de acción de 10 pasos.
- Baseline non-ICL: sirve como referencia sin aprendizaje en contexto para comparar con variantes ICL de VICTR.
- Inferencia autocontenida: no necesita checkpoint base de pi0.5 adicional.
- Verificación de integridad de pesos mediante SHA256 y descarga con revisiones inmutables.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Reproducción de resultados de investigación: ejecutar la guía de LIBERO-100 para replicar el resultado 567/1.500 de la Tabla III del artículo VICTR y validar comparativas con métodos ICL.
- Evaluación comparativa de políticas: usar este checkpoint como baseline non-ICL frente a variantes con aprendizaje en contexto bajo la misma partición 70/30 de tareas.
- Desarrollo de pipelines de evaluación robótica: integrar el checkpoint en scripts de rollout con CUDA, OpenGL/EGL y los entornos descritos en la guía del repositorio.
- Auditoría de reproducibilidad: verificar pesos mediante `FILES.json` y `SHA256SUMS` antes de ejecutar experimentos, garantizando revisiones de modelo inmutables.
- Estudio de particiones de datos: analizar el efecto de la división 40/10 de demostraciones de consulta/contexto sobre el rendimiento de la política.
- Pruebas de regresión en CPU: ejecutar los tests de regresión en CPU que, según la model card, pasan, antes de lanzar reproducciones completas en GPU.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Rollouts exitosos en LIBERO-100 (Tabla III, VICTR) | 567 / 1.500 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 12,4 GB en disco, pero no se indica el requisito de VRAM).
- GPU recomendadas: no disponible; la model card indica que se requieren CUDA, OpenGL/EGL y recursos de GPU, sin especificar modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la evaluación se realiza mediante los scripts del repositorio `ai4ce/VICTR` (rama `IC-VFE`), con entorno Python y checkpoint Orbax.
- Latencia y throughput: no disponibles.
- Nota de estado: los tests de regresión en CPU pasan, pero no se ha completado una reproducción completa en GPU desde cero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VICTR LIBERO-100 pi0.5 non-ICL baseline | No disponible | No disponible (horizonte de acción 10) | 567/1.500 rollouts (Tabla III) | No disponible | Hugging Face (0 descargas, 0 likes) |
| Variantes ICL de VICTR | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Repositorio `ai4ce/VICTR` |
| Otras políticas LIBERO-100 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con modelos alternativos.

## Limitaciones y advertencias

- Modelo específico de robótica para LIBERO-100; no es un modelo de lenguaje ni de propósito general.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- La model card advierte de que no se ha completado una reproducción completa en GPU desde cero; solo los tests de regresión en CPU están verificados.
- Requiere descargar demostraciones de LIBERO desde la fuente oficial y construir los corpus derivados localmente; no se incluyen en el repositorio.
- Dependencias estrictas: CUDA, OpenGL/EGL, recursos de GPU y revisiones de dependencias fijadas en la guía del repositorio.
- El paquete excluye estado de optimizador y de entrenamiento reanudable, por lo que no sirve para continuar el entrenamiento.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas: no aplican en el sentido habitual de un LLM, pero no hay información disponible sobre sesgos de la política en el entorno.
- El resultado de 567/1.500 corresponde a una partición concreta de tareas y demostraciones; no debe extrapolarse a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-pi05-baseline-inference
- Artículo VICTR: https://arxiv.org/abs/2611.08698
- Página del proyecto: https://ai4ce.github.io/VICTR/
- Repositorio GitHub (rama IC-VFE): https://github.com/ai4ce/VICTR/tree/IC-VFE
- Guía de evaluación LIBERO-100: https://github.com/ai4ce/VICTR/blob/IC-VFE/libero100/README.md
- Repositorio GitHub: https://github.com/ai4ce/VICTR
