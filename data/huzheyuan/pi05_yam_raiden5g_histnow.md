# huzheyuan/pi05_yam_raiden5g_histnow

## Resumen

`huzheyuan/pi05_yam_raiden5g_histnow` es una colección de checkpoints de política robótica derivados de `physical-intelligence/pi05_base` (pi0.5), un modelo visión-lenguaje-acción (VLA) con decodificación por flow matching. El autor (huzheyuan) los ha entrenado para el robot bimanual YAM de la Universidad de Washington, que opera a 30 Hz, y los publica como handoff de despliegue para sus colaboradores. El objetivo concreto es la manipulación de prendas de vestir (garment folding) en cinco repositorios de datos denominados `raiden_five_garments`.

La innovación central es la condicionalización por historial de acciones: además de la observación visual y el prompt de subtarea, el modelo lee una ventana de acciones pasadas (60 pasos, 2 s a 30 Hz) que se comprime en cuatro tokens mediante pooling. Esto permite políticas más estables en tareas de contacto prolongado, como doblar ropa, donde el estado del tejido depende de la secuencia de acciones previas. Varias configuraciones incorporan además RTC (real-time chunking) para ejecutar fragmentos de acción con un prefijo comprometido mientras se replanifica.

El repositorio ocupa 72,9 GB e incluye múltiples configuraciones (adversarial, baseline, variantes `solf` y `flf`, con y sin RTC, a 12k y 24k pasos). El modelo tiene unos 3,3 B parámetros en bf16 en inferencia: un VLM de 2 B con LoRA y un action expert de 300 M con fine-tuning completo. La licencia no está declarada en la información disponible, lo que supone un caveat relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (`Pi0History` / `Pi0HistoryRTC`): VLM de 2 B + action expert de 300 M, flow matching, módulo de condicionamiento por historial de acciones |
| Parametros totales | ~3,3 B (bf16 en inferencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto textual; ventana de historial de acciones de 60 pasos (2 s a 30 Hz) y chunks de 30 acciones (1 s) |
| Tipos de cuantizacion | no disponible (los checkpoints se sirven en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (el prompt es una cadena de subtarea; el VLM base es multilingüe, pero no se declara soporte) |
| Licencia | no disponible |
| Formato de pesos | checkpoints openpi con layout `<config_name>/<exp_name>/<step>/{params,assets}` (norm stats en `assets/`); no se indica safetensors explícitamente |
| Modelo base | `physical-intelligence/pi05_base` |
| Frecuencia de control | 30 Hz (YAM de UW) |
| Acciones por chunk | 30 (1,0 s) |
| Historial de acciones | 60 pasos (2,0 s), pooling de 15 por token (4 tokens) |
| RTC max delay | 8 pasos (< 267 ms) en configuraciones RTC |
| Pasos de entrenamiento | 12k (5 épocas) o 24k (10 épocas) según configuración |
| Tamaño del repo | 72,9 GB |

## Arquitectura y entrenamiento

El modelo parte de pi0.5, una política VLA que combina un backbone VLM con un experto de acción que genera trayectorias mediante flow matching. Sobre esa base, el autor añade un módulo de historial de acciones: el modelo recibe las últimas 60 acciones ejecutadas, las agrupa en ventanas de 15 y las proyecta en cuatro tokens de condicionamiento que se concatenan a la entrada del experto de acción. El entrenamiento usa LoRA sobre el VLM de 2 B y fine-tuning completo del action expert de 300 M, inicializado desde `pi05_base`. La receta a 30 Hz es una traslación en tiempo real de la receta original a 60 Hz: chunk de 60 → 30, historial de 120 → 60, pooling de 30 → 15 y `rtc_max_delay` de 16 → 8.

Los datos provienen de repositorios de demostraciones teleoperadas en el YAM bimanual, divididos en rondas baseline y rondas adversariales (diseñadas para cubrir fallos y recuperaciones). Hay variantes entrenadas con 5 repositorios adversariales, con 8 repositorios baseline, y variantes `solf` y `flf` sobre los datasets `VattanaryT/..._singleout_layflat` y `..._filtered_lay_flat`. Las configuraciones RTC permiten que el cliente comprometa un prefijo de acciones y replanifique el resto, con un intervalo de replanificación de 15 pasos. Las variantes `h60k120_stall2s_10ep` cambian los tamaños de ventana (120 filas de historial, chunks de 60) y requieren un broker distinto en el cliente.

## Capacidades

- Generación de acciones robóticas bimanuales a 30 Hz condicionadas por imagen y por una instrucción de subtarea en texto.
- Condicionamiento por historial de acciones (60 pasos, 4 tokens) para tareas de manipulación prolongada y contacto con tejido.
- Ejecución con RTC: prefijo comprometido y replanificación asíncrona con retardo máximo acotado (8 pasos en configuraciones RTC).
- Control de dos brazos con dimensión de estado y acción de 14 (según el broker documentado).
- Cambio de subtarea mediante prompt de texto y reinicio de estado con `broker.reset()`.
- Autotest sin robot (`raiden_selftest.py`) y warmup del servidor (`warmup_policy.py`) para validar el despliegue.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Doblado de prendas de vestir en robot bimanual: es el caso principal para el que se entrenaron los checkpoints; el historial de acciones permite adaptar la política a la evolución del tejido durante el plegado.
- Despliegue en el YAM de UW a 30 Hz: el cliente `RTCHistoryActionChunkBroker` con `history_horizon=60`, `replan_interval=15` y `rtc_max_delay=8` está diseñado para el contrato exacto de entrenamiento y servicio.
- Investigación en condicionamiento por historial: las variantes adversarial vs. baseline permiten estudiar el efecto de datos de recuperación de fallos sobre la estabilidad de la política.
- Comparación de recetas de control en tiempo real: los pares con y sin RTC (mismas épocas y datos) permiten aislar el efecto del chunking en tiempo real sobre la latencia y la calidad de la ejecución.
- Validación previa a la ejecución física: el autotest y el warmup permiten verificar que el checkpoint y el cliente son compatibles antes de conectar el robot.
- Reentrenamiento y ajuste fino sobre `pi05_base`: la configuración `yam_raiden.py` y el docstring del módulo sirven como registro de diseño para reproducir o extender la receta a otras frecuencias de control.
- Evaluación de generalización a prendas: las variantes `solf` y `flf` sobre datasets filtrados permiten medir el impacto de la selección de datos en la tarea de lay-flat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito, tasas de doblado ni comparaciones cuantitativas con otras políticas; solo documenta configuraciones, tamaños de ventana y pasos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7 GB en bf16 para los ~3,3 B parámetros, más overhead de activaciones y del servidor; la model card indica que una GPU CUDA con al menos 24 GB es suficiente para servir.
- GPU recomendadas: cualquier GPU CUDA con 24 GB o más (RTX 3090, RTX 4090, A10, L4, A100, H100); no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) según el requisito declarado.
- Opciones de despliegue: `scripts/serve_policy.py` del repositorio openpi (servidor websocket), cliente `packages/openpi-client` (numpy, msgpack, websockets); no se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: el bucle de control es de 30 Hz (33 ms por paso); con RTC el retardo máximo del prefijo comprometido es de 8 pasos (< 267 ms). No se publican cifras de throughput del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `huzheyuan/pi05_yam_raiden5g_histnow` | ~3,3 B | historial de 60 acciones, chunk de 30 | pi0.5 + historial de acciones + RTC | no disponible | Hugging Face, 0 descargas |
| `physical-intelligence/pi05_base` | ~3,3 B (2 B VLM + 300 M action expert) | no disponible | pi0.5 base, flow matching | no disponible | Hugging Face (modelo base) |
| Políticas VLA openpi de la comunidad | no disponible | no disponible | derivadas de pi0/pi0.5 | variable | no disponible |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Modelo altamente específico: entrenado para el YAM bimanual de UW a 30 Hz y para doblado de prendas; no es un modelo general de robótica ni de texto.
- Dependencia estricta del contrato cliente-servidor: los tamaños de historial, chunk y pooling deben coincidir exactamente con la configuración entrenada; las variantes `h60k120_stall2s_10ep` requieren un broker distinto (120 filas de historial, chunks de 60).
- El código de referencia está en un fork privado (`Leo428/openpi_exploration`, rama `yam/budget-prep`); el acceso debe solicitarse al autor, lo que limita la reproducibilidad.
- Riesgo de alucinación y de acciones fuera de distribución ante objetos, iluminación o prendas no vistas en los repositorios de entrenamiento; no se documentan evaluaciones de robustez.
- Sin datos publicados de tasa de éxito, sesgos o comportamiento ante fallos; la validación debe hacerse con el autotest y con pruebas físicas controladas.
- El repositorio es grande (72,9 GB) y algunos checkpoints de 10 épocas se suben a medida que terminan, por lo que la disponibilidad puede ser parcial.
- No se declaran idiomas soportados para el prompt de subtarea; la interfaz de texto debe tratarse como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huzheyuan/pi05_yam_raiden5g_histnow
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
- Código (fork privado, acceso bajo petición): https://github.com/Leo428/openpi_exploration, rama `yam/budget-prep`
- Configuraciones de entrenamiento citadas: `src/openpi/training/configs/yam_raiden.py`
- Script de servicio: `scripts/serve_policy.py`
- Autotest: `examples/yam/eval/raiden_selftest.py`
- Warmup: `examples/yam/online/warmup_policy.py`
- Cliente: `packages/openpi-client`
