# Eurong2/rldx2-openarm-gr1mix-1227

## Resumen

RLDX-2 OpenArm GR1Mix es un checkpoint de política robótica bimanal publicado por el usuario Eurong2 en Hugging Face, derivado de RLDX-2 (release 2026-11) con backbone Cosmos3-Nano. El modelo genera comandos articulares de 28 dimensiones para el robot OpenArm, en secuencias de 32 pasos a 20 Hz, a partir de entrada visual (imagen RGB más render del robot) y una instrucción textual en lenguaje natural.

La peculiaridad de esta variante "gr1mix" es la composición mixta del entrenamiento: 7.412 episodios simulados de OpenArm (67 %) mezclados con 3.892 demostraciones de RoboCasa GR1 convertidas a OpenArm y filtradas en MuJoCo (33 %). Existe un segundo run (`oa_v5sq20gr1rv`) que añade 554 episodios de teleoperación real, pero solo para predicción de vídeo, con la pérdida de acción desactivada. En ninguno de los dos runs se utilizó acción de robot real como supervisión.

El modelo es relevante para la comunidad de robótica open source porque explora la transferencia de datos de manipulación de mesa (GR1/RoboCasa) a una morfología bimanal distinta (OpenArm) mediante conversión y filtrado físico, y porque expone un servidor de política HTTP listo para servir con el código del autor. El repositorio ocupa 95,2 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (backbone Cosmos3-Nano según la model card; no se detalla si es transformer, difusión o híbrido) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica como modelo de lenguaje; ventana de observación no especificada) |
| Tipos de cuantizacion | No disponible (pesos en DCP; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles (la instrucción se ejemplifica en inglés: "Move the bottle to the container") |
| Licencia | No disponible |
| Formato de pesos | DCP (`model/` con `.metadata` y ficheros `__*_0.distcp`) |

## Arquitectura y entrenamiento

La model card indica que se parte del backbone Cosmos3-Nano y se ajusta como política bimanal de OpenArm con salida de 28 dimensiones articulares, 32 pasos por predicción y frecuencia de 20 Hz. La entrada de la política es imagen RGB más render del robot, y la instrucción es una frase de tarea plana sin marcador de resultado. El entrenamiento se programa con batch 32 y 60.000 pasos; el checkpoint `iter_000030000` es intermedio y `iter_000060000` es el final, previsto para el 2026-12-28.

Los datos de entrenamiento del run principal combinan 7.412 episodios simulados de OpenArm (67 %) con 3.892 demostraciones de RoboCasa GR1 de manipulación de mesa convertidas a OpenArm y filtradas en MuJoCo (33 %), incluyendo una pequeña partición retenida (343 simulados y 106 GR1). El run alternativo `oa_v5sq20gr1rv` reparte 60 % / 30 % / 10 %, donde ese 10 % corresponde a 554 episodios de teleoperación real usados exclusivamente para predicción de vídeo, con la pérdida de acción desactivada. No se documenta uso de RLHF, DPO ni datos de acción de robot real en ninguno de los dos runs.

## Capacidades

- Generación de comandos articulares de 28 dimensiones para el robot bimanal OpenArm, en secuencias de 32 pasos a 20 Hz.
- Condicionamiento por imagen RGB y render del robot (entrada multimodal visual).
- Condicionamiento por instrucción textual en lenguaje natural (por ejemplo, "Move the bottle to the container").
- Predicción de vídeo en el run `gr1rv`, donde los episodios reales solo supervisan esta modalidad.
- Servido mediante API HTTP: `POST /act` con `rgb`, `state` (vector de 28), `caption` y `render` en base64, que devuelve las acciones.
- Parámetros de inferencia configurables en el servidor: número de pasos (por defecto 4) y guía/guidance (por defecto 3,0).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Investigación en transferencia entre morfologías: usar el checkpoint para evaluar cuánto conocimiento de manipulación de mesa de GR1/RoboCasa se transfiere a OpenArm tras conversión y filtrado en MuJoCo, comparando contra el baseline simulado puro (`Eurong2/rldx2-openarm-simonly`).
- Evaluación de políticas en simulación: servir el modelo con `rj/policy_server_openarm.py` y medir la tasa de éxito en tareas de OpenArm en MuJoCo antes de cualquier despliegue físico.
- Servido de bajo nivel en un loop de control a 20 Hz: el endpoint `/act` devuelve 32 acciones por llamada, suficiente para 1,6 s de trayectoria por petición, lo que permite cerrar el lazo desde un controlador externo.
- Generación de datos sintéticos de trayectorias: usar las 32 acciones por inferencia como propuestas para generar episodios de entrenamiento adicionales, validando después en simulación.
- Predicción de vídeo para modelado del entorno: la variante `gr1rv` incorpora 554 episodios reales para predecir observaciones futuras, útil para evaluar modelos de mundo sobre escenas reales.
- Estudio de ablación sobre datos reales con pérdida de acción desactivada: comparar `gr1mix` frente a `gr1mixrv` aísla el efecto de añadir observaciones reales sin supervisión de acción.
- Reproducción de pipelines de curado de datos: el flujo de convertir demostraciones GR1 a la morfología OpenArm y filtrarlas en MuJoCo puede reutilizarse como referencia metodológica para otros robots bimanales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta tasas de éxito, errores articulares, latencias ni comparaciones cuantitativas.

## Requisitos de hardware

- El repositorio completo ocupa 95,2 GB, por lo que alojar el checkpoint en disco o en un volumen de red requiere al menos esa capacidad (y más si se descargarán también el backbone Cosmos3-Nano y el VAE referenciados en `config.yaml`).
- VRAM estimada para inferencia: no disponible. La model card no indica tamaño de parámetros ni huella de memoria; con pesos en formato DCP, la carga en memoria se recomienda al menos en el orden del tamaño del checkpoint, pero no hay dato del autor.
- GPU recomendadas: no disponible. No se documentan A100, H100, RTX 4090 ni requisitos mínimos.
- Ajuste en GPU de consumo: no se puede confirmar; sin tamaño de parámetros no es posible afirmar que quepa en una RTX 4090 o similar.
- Opciones de despliegue: servidor de política propio del autor, `rj/policy_server_openarm.py`, ejecutado con `.venv/bin/python` y argumentos `<run dir> <30000 o 60000> <port> [num_steps=4] [guidance=3.0]`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (formatos y caso de uso incompatibles con esos motores).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eurong2/rldx2-openarm-gr1mix-1227 | Política bimanal OpenArm (32 acciones x 28 dim a 20 Hz) | 7.412 sim + 3.892 GR1 convertidas | DCP | No disponible | Hugging Face, repo 95,2 GB |
| Eurong2/rldx2-openarm-simonly (`oa_v5sq20_oursie_rel_b32_60k`) | Política bimanal OpenArm, baseline sin GR1 | Solo simulación OpenArm | DCP | No disponible | Hugging Face (citado en la model card como baseline) |
| Eurong2/rldx2-openarm-gr1mixrv (`oa_v5sq20gr1rv`) | Variante con episodios reales solo para vídeo | 60 % sim / 30 % GR1 / 10 % teleoperación real | DCP | No disponible | Referenciado en la model card del mismo repo/base |

No se dispone de datos de benchmarks ni de tamaño de parámetros para comparar rendimiento numérico frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El entrenamiento mezcla dos dominios (simulación OpenArm y demostraciones GR1 convertidas), lo que puede introducir sesgo hacia las escenas de mesa de RoboCasa.
- Riesgo de alucinación: no disponible en término probabilístico; al ser una política de robótica, el riesgo corresponde a acciones fuera de distribución no cuantificadas en la model card.
- Ninguno de los dos runs usa acción de robot real: no hay evidencia en la documentación de que la política haya sido validada sobre el robot físico OpenArm.
- El checkpoint final (`iter_000060000`) estaba planificado para el 2026-12-28; en el momento de la publicación solo consta `iter_000030000` como intermedio.
- Normalización crítica: la model card advierte explícitamente de que la normalización de estos runs difiere de la de los runs solo-simulación; debe usarse el índice de episodios propio del run (`openarm_index/oa_v5sq20gr1.json` o `oa_v5sq20gr1rv.json`) y no reutilizar `oa_v5sq20.json`.
- Configuración: para servir en el robot debe usarse `config.yaml` (no `config_train.yaml`), que difiere en `task_balance` (valor solo de entrenamiento) y en las rutas del checkpoint base y del VAE.
- Preprocesado de imagen: hay que enviar la imagen completa de cámara; el servidor de política aplica internamente el recorte central 0,9. Enviar una imagen ya recortada alteraría la política.
- La instrucción debe ser la frase de tarea sin marcador de resultado; instrucciones con plantilla o etiquetas pueden degradar el comportamiento.
- `config.yaml` contiene rutas de clúster (checkpoint base, VAE, `OA_INDEX`) que hay que reescribir para el entorno de despliegue.
- Licencia no disponible: no es posible confirmar permisos de uso comercial ni redistribución de los pesos.
- Idiomas: la model card solo documenta instrucciones en inglés; no se recomienda asumir comprensión de español u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-gr1mix-1227
- Baseline solo simulación: https://huggingface.co/Eurong2/rldx2-openarm-simonly
- Código y servido: https://github.com/EuroMinyoung186/openarm-mine (directorio `base/`)
- Paper de RLDX-2: no disponible
- Blog o demo: no disponible
