# Davi-gomes/phd-classification

## Resumen

`Davi-gomes/phd-classification` es un repositorio de Hugging Face que contiene una implementación de un Tiny Transformer orientado a tareas de clasificación. Lo publica el usuario Davi-gomes y, según su propia model card, no se trata de un modelo entrenado ni de una release con benchmarks, sino de un punto de partida reproducible: un esqueleto de arquitectura con configuración explícita y un checkpoint de inicialización válido para pruebas de humo. El checkpoint publicado no ha sido entrenado ni auditado.

El modelo es extremadamente pequeño: 33.088 parámetros totales según los pesos en safetensors, lo que lo sitúa varios órdenes de magnitud por debajo de cualquier transformer utilizable en producción. La arquitectura declarada combina atención dilatada, fusión tipo Tucker, activación approx gelu y normalización scalenorm, todo ello bajo una implementación personalizada que requiere un adaptador explícito para cargarse con APIs genéricas.

Su relevancia es, por tanto, didáctica o experimental: sirve como plantilla para reproducir experimentos de clasificación con un coste computacional mínimo y como base para validar pipelines de entrenamiento antes de escalar. No debe confundirse con un modelo listo para inferencia real, ya que sus pesos son aleatorios (inicialización) y no existe ninguna métrica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny Transformer con atención dilatada, fusión Tucker, activación approx gelu y normalización scalenorm |
| Parametros totales | 33.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

La arquitectura es un Tiny Transformer de escala "base" según la nomenclatura del autor, con atención dilatada (dilated attention) en lugar de atención densa estándar, fusión de características mediante descomposición de Tucker, activación approx gelu y normalización scalenorm. El repositorio incluye `config.json` con los ajustes generados de arquitectura y `training_args.json` con la receta de experimento por defecto: optimizador AdamW y un schedule de tipo "step". Estos valores son puntos de partida del script, no evidencia de un entrenamiento completado.

No se ha publicado información sobre volumen de tokens de entrenamiento, composición del dataset, ni sobre fases de RLHF, DPO o ajuste supervisado. El checkpoint `model.safetensors` es una inicialización válida para pruebas de humo, no un modelo entrenado. El autor indica explícitamente que no se reclama ninguna puntuación de benchmark en el repositorio y que, para una evaluación significativa, deben entrenarse todas las baselines con la misma exposición de datos, presupuesto de tuning y semillas aleatorias.

## Capacidades

- Definición de una arquitectura de clasificación en PyTorch con implementación propia (`run.py`).
- Punto de entrada ejecutable con ejemplo de smoke test en el bloque `__main__` del script.
- Configuración explícita de arquitectura y de receta de entrenamiento en archivos JSON separados.
- Checkpoint de inicialización cargable en safetensors para validar el flujo de carga.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta ningún modo especial (thinking, visión, audio).

## Casos de uso

- Pruebas de humo de pipelines de entrenamiento: el checkpoint de inicialización permite verificar que el bucle de entrenamiento, la carga de pesos y el cálculo de pérdida funcionan antes de escalar a modelos mayores.
- Plantilla didáctica de arquitectura: sirve para estudiar variantes como atención dilatada, fusión Tucker o normalización scalenorm en un entorno de 33.088 parámetros, con coste computacional despreciable.
- Reproducción de experimentos controlados: la separación entre `config.json` y `training_args.json` facilita fijar semillas y recetas comparables entre baselines.
- Validación de adaptadores de carga personalizados: al no ser compatible con APIs automáticas genéricas, es útil para probar adaptadores explícitos antes de aplicarlos a modelos propios.
- Docencia y formación: permite ilustrar el ciclo completo de definición, configuración y entrenamiento de un transformer de clasificación en una sola sesión.
- Base para ablaciones de componentes: al ser un esqueleto mínimo, se pueden sustituir atención, fusión o normalización de forma aislada y medir el efecto con bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no se reclama ninguna puntuación y que el checkpoint no ha sido entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 33.088 parámetros, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; no requiere A100, H100 ni RTX 4090. Una GPU integrada o CPU es suficiente.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o inferiores.
- Opciones de despliegue: al ser una implementación personalizada, requiere ejecutar `run.py` o escribir un adaptador explícito; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; con este tamaño serían del orden de microsegundos por muestra en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Davi-gomes/phd-classification | 33.088 | no disponible | apache-2.0 | Checkpoint de inicialización, sin entrenar |
| Modelos de clasificación tipo DistilBERT | ~66 M | 512 tokens | apache-2.0 | Entrenados y evaluados en GLUE |
| Modelos de clasificación tipo TinyBERT | ~14,5 M | 512 tokens | apache-2.0 | Entrenados y evaluados en GLUE |

La comparación es orientativa: los modelos tipo DistilBERT y TinyBERT son releases entrenadas con métricas publicadas, mientras que este repositorio es un esqueleto sin entrenamiento. No se dispone de datos de benchmarks para una comparación cuantitativa directa.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: los pesos son de inicialización y no producen predicciones útiles.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según la propia model card.
- No se documentan sesgos conocidos, pero al no haber entrenamiento no hay evaluación posible de los mismos.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí riesgo de interpretar erróneamente las salidas como predicciones válidas.
- No se especifican idiomas soportados ni longitud de contexto; no apto para tareas multilingües sin validación previa.
- Licencia apache-2.0 permite uso comercial del código y pesos, pero el autor advierte de revisar por separado los términos de los datos de origen si se usan datasets externos.
- Requiere un adaptador explícito para cargarse con APIs automáticas genéricas; no es plug-and-play.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto aquí publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Davi-gomes/phd-classification
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
