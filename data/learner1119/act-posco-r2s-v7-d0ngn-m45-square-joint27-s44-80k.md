# learner1119/act-posco-r2s-v7-d0ngn-m45-square-joint27-s44-80k

## Resumen
`act-posco-r2s-v7-d0ngn-m45-square-joint27-s44-80k` es un checkpoint de una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` y corresponde a un experimento de la "escalera de datos" POSCO v7: manipular un saggar cuadrado (una bandeja refractaria) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha. No es un modelo de lenguaje, sino un modelo de imitación que mapea observaciones (dos cámaras y estado articular) a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha).

El interés del repositorio es metodológico: documenta una ablación concreta sobre datos de demostración (ruido D0NG con excursiones etiquetadas, 45 layouts reales conservados por las siete variantes de la escalera, modelo real2sim en MuJoCo con el saggar de 400 g y la pantalla derecha como muro de colisión) y un entrenamiento de 80.000 pasos con semilla 44 en una NVIDIA B200, guardando checkpoint cada 10.000 pasos. El repo ocupa 0,2 GB y contiene pesos más estadísticas de normalización.

La relevancia es acotada: sirve como referencia reproducible para quien investigue ACT, chunking de acciones y robustez frente a ruido en datos de imitación, no como modelo de propósito general. No hay pipeline, licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementación de LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; chunk de acciones de 30 pasos |
| Tipos de cuantizacion | no disponible; pesos en `checkpoint-<step>/model.pt` (PyTorch) |
| Idiomas soportados | no disponible (modelo de robótica, sin salida textual) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` por checkpoint (cada 10.000 pasos hasta 80.000), con pesos y estadísticas de normalización |
| Entrada | Cámaras head + right wrist (render MuJoCo), imágenes 192 x 336 |
| Salida | `joint27`: objetivos articulares absolutos (brazo derecho 7 + mano derecha 20) |
| Entrenamiento | AdamW 5e-5, batch 32, 80.000 pasos, semilla 44, una NVIDIA B200 |

## Arquitectura y entrenamiento
ACT es un transformer con encoder de imágenes y decoder que predice un chunk de 30 acciones futuras en lugar de una sola acción, lo que reduce el error de acumulación y suaviza la política. En este caso se entrena con normalización mean/std sobre el estado y la acción, con dos flujos de cámara (cabeza y muñeca derecha) renderizados en MuJoCo y un estado de 27 articulaciones.

Los datos provienen del conjunto `posco_r2s_v7_d0ngn_m45_square_joint27`: una base D0NG más 6 excursiones de hasta 0,075 rad (ninguna dentro de 0,5 s de las fases de cierre y apertura) con etiqueta que vuelve a la trayectoria D0NG, al estilo DART, como en la variante D5. Se usan 45 layouts reales (los 45 que conservaron las siete variantes de la escalera) y un modelo real2sim de MuJoCo con el saggar de 400 g y la pantalla derecha modelada como muro de colisión. No se documenta número de episodios, tokens ni composición detallada del dataset.

## Capacidades
- Política de imitación de una sola tarea: llevar el saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Predicción de chunks de 30 acciones con objetivos articulares absolutos de 27 DoF.
- Fusión de dos vistas de cámara (head y wrist) con el estado articular.
- No es un modelo de lenguaje: no genera texto, código ni razonamiento.
- No hay soporte declarado de tool calling, agentes, capacidades multilingües, visión general ni modo de razonamiento.

## Casos de uso
- Reproducción de experimentos de ACT: cargar `checkpoint-<step>/model.pt` en LeRobot 0.4.4 para comparar curvas de entrenamiento entre los 8 checkpoints guardados.
- Estudio de robustez al ruido en datos: usar las excursiones D0NG etiquetadas como referencia para medir cómo afecta el ruido de 0,075 rad a la precisión de colocación.
- Validación real2sim: ejecutar la política en el modelo MuJoCo con el saggar de 400 g y la pantalla derecha como muro para comprobar transferencia antes de pasar al robot físico.
- Benchmark de ablaciones: comparar esta variante D0NGN con las otras seis de la escalera POSCO v7 sobre los mismos 45 layouts.
- Docencia y formación en imitación robótica: ejemplo completo de pipeline LeRobot con normalización mean/std, chunking de 30 y entrenamiento en una sola GPU B200.
- Análisis de checkpoints intermedios: evaluar si 10.000, 20.000 o 40.000 pasos bastan para la tarea, dado que se guarda un checkpoint cada 10.000.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia: el repo pesa 0,2 GB, por lo que los pesos caben holgadamente en cualquier GPU consumer; la VRAM real depende de las dos cámaras a 192 x 336 y del batch, no disponible.
- Entrenamiento documentado en una NVIDIA B200; no se indica tiempo total ni consumo.
- GPU recomendadas para inferencia: cualquier GPU con al menos unos pocos GB de VRAM (RTX 3060 o superior es suficiente por tamaño de pesos); para entrenamiento, GPU de datacenter tipo B200 según el autor.
- Despliegue: LeRobot 0.4.4 (carga de `model.pt` con estadísticas); no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngn-m45-square-joint27-s44-80k | ACT, una tarea | no disponible | chunk 30 | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otras variantes de la escalera POSCO v7 (D0NG, D5, etc.) | ACT, una tarea | no disponible | chunk 30 | no disponible | mencionadas en la model card, sin enlaces |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | configurable | no disponible | repositorio LeRobot |

No hay datos públicos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias
- Modelo de una sola tarea y un solo entorno simulado; no generaliza a otras tareas ni objetos.
- Entrenado sobre 45 layouts reales y render MuJoCo; el gap real2sim no está cuantificado en la información disponible.
- Sin licencia declarada: no se puede asumir uso comercial permitido.
- Sin pipeline, idiomas ni métricas publicadas; 0 descargas y 0 likes, sin validación externa.
- Los pesos están en `model.pt` con estadísticas de normalización; requieren la versión 0.4.4 de LeRobot y el script `posco_act_task_train.py` para reproducir.
- Riesgo de sobreajuste a los 45 layouts y a la configuración de cámaras (192 x 336) documentada.

## Enlaces
- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngn-m45-square-joint27-s44-80k
- LeRobot (dependencia declarada en la model card): no se proporciona enlace en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible
- Paper de ACT y resto de referencias: no disponibles en la información proporcionada
