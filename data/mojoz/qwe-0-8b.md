# mojoz/qwe-0.8b

## Resumen

qwe-0.8b es un fine-tune de Qwen/Qwen3.5-0.8B publicado por el usuario mojoz el 20 de diciembre de 2026. El modelo aplica una combinacion de tecnicas experimentales poco convencionales: programacion en espacio de pesos (Weight-Space Programming, WSP v3), un ajuste supervisado y DPO de baja divergencia KL orientado a "computer use" y reflexion sobre codigo, y un mundo latente JEPA entrenado aparte para predecir transiciones de interfaz grafica.

El modelo conserva los 488 tensores del modelo base, incluida la torre de vision, y modifica 320 tensores del componente linguistico. Con 873.438.784 parametros totales y un repositorio de 15,8 GB (que incluye pesos en safetensors y el fichero `jepa_gui_world_model.pt`), esta pensado para tareas de automatizacion de GUI, uso de herramientas y reflexion sobre codigo, no como un asistente generalista.

Su relevancia es mas metodologica que de rendimiento: documenta un caso de entrenamiento completo realizado en una Tesla T4 con LoRA de rango 16 y una perdida KL media de 0,3199, con mejoras reportadas en NLL de computer use (de 1,3185 a 0,8168) y margen de preferencia DPO (de +0,3127 a +0,6654) sobre datos no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con torre de vision; fine-tune con LoRA multi-capa y proyeccion en espacio de pesos |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la model card menciona anclas de replay en chino, ingles y Python) |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo) y PyTorch `.pt` (`jepa_gui_world_model.pt`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B sin modificar y le aplica tres intervenciones. Primero, Weight-Space Programming v3: una proyeccion ortogonal de rango 1 exacta (`alpha=1.0`, `top_k=64`) sobre los tensores `mlp.down_proj` de las capas 15 y 19. Segundo, un LoRA multi-capa con `rank=16`, `alpha=32`, tasa de aprendizaje `6e-5`, `lambda_kl=0.40` y 3 epocas, aplicado a las MLP de las capas 12 a 23 y a la atencion completa de las capas 15, 19 y 23, dejando intactos los embeddings atados. El entrenamiento del LoRA se ejecuto en una Tesla T4 y reporta una `mean_KL` de 0,3199 respecto al modelo base.

Los datos de entrenamiento son sinteticos o generados: acciones XML de computer use predichas por un JEPA (`<gui_window>`, `<gui_click>`, `<gui_right_click>`, `<gui_drag>`, `<gui_scroll>`, `<gui_type>`, `<gui_hotkey>`, `<jepa_predict>` y recuperacion ante sorpresa alta), co-entrenadas de forma conjunta con reflexion sobre codigo (`<bash>`, `<read_file>`, `<edit_file>`, `<websearch>`, `<webread>`) y anclas de replay generales. Ademas, el repositorio incluye un `JEPAWorldModel` entrenado con SADL (arXiv:2611.21596), SIGReg y CKA centrada de `open_solved_jepa` como mecanismos anti-colapso: la perdida bajo de 1,1464 a 0,1549, con `f_H=0.9970`, `erank_H=3.51` y una separacion de 5,53x entre sorpresa valida (0,0043) y fallida (0,0240). La model card no especifica el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto en rol de asistente y anclas de replay en chino, ingles y Python.
- Computer use mediante acciones XML estructuradas: gestion de ventanas (enfocar, maximizar, minimizar, restaurar, redimensionar, mover, cerrar, cambiar), clics, doble clics, botones, clic derecho, arrastre (deslizadores, ficheros, Kanban, barra de titulo, barra de desplazamiento), desplazamiento en cuatro direcciones con seleccion de panel, escritura y atajos de teclado.
- Uso de herramientas de codigo: bash, lectura de ficheros, edicion de ficheros, busqueda web y lectura web.
- Reflexion sobre codigo: analisis y correccion de errores en el flujo de trabajo de programacion.
- Prediccion de transiciones GUI mediante el mundo latente JEPA incluido y recuperacion ante sorpresa alta.
- Ajuste por preferencias (DPO) con margen positivo (+0,6654) en datos no vistos.
- Vision: la torre de vision del modelo base se conserva intacta en los pesos, pero la model card no documenta tareas de vision entrenadas.

## Casos de uso

- Automatizacion de escritorio de escritorio remoto o entornos de prueba: el modelo emite acciones XML de ventana, clic y arrastre que un ejecutor puede traducir a llamadas de sistema, lo que permite pilotar aplicaciones de escritorio en tareas de QA repetitivas.
- Agentes de computer use sobre navegador o aplicaciones de productividad: las acciones `<gui_scroll>`, `<gui_type>` y `<gui_hotkey>` cubren flujos como rellenar formularios, gestionar tableros Kanban o navegar listas largas.
- Recuperacion ante fallos de interfaz: el par modelo + `JEPAWorldModel` permite detectar transiciones GUI de sorpresa alta (0,0240 frente a 0,0043 valida) y activar reintentos o rutas alternativas.
- Asistente de programacion con reflexion: las herramientas `<bash>`, `<read_file>` y `<edit_file>` permiten construir un agente que lee codigo, ejecuta pruebas y propone parches, con reflexion documentada en datos no vistos (NLL de reflexion de codigo 0,6312).
- Investigacion en mundo modelo JEPA: el fichero `jepa_gui_world_model.pt` sirve como caso de estudio reproductible de entrenamiento anti-colapso con SADL, SIGReg y CKA centrada en tareas de interfaz.
- Experimentos de bajo coste en hardware modesto: al ser un modelo de 0,8B y estar todo el pipeline entrenado en una T4, es un banco de pruebas asequible para tecnicas de WSP, LoRA de baja KL y DPO en entornos academicos.
- Enrutamiento de acciones en agentes multi-paso: las etiquetas etiquetas think mencionadas en la model card no aparecen; el modelo opera con etiquetas XML especificas que facilitan el parseo y la validacion de acciones.

## Benchmarks y rendimiento

Resultados reportados por el autor en evaluacion sobre datos no vistos (held-out):

| Metrica (held-out no visto) | WSP v3 base | Unified JEPA GUI + Reflection SFT/DPO | Delta |
|---|---:|---:|---:|
| `gui_computer_use_NLL` (menor mejor) | 1,3185 | 0,8168 | -0,5017 |
| `coding_reflection_NLL` (menor mejor) | 0,6760 | 0,6312 | -0,0448 |
| `dpo_pref_margin` (mayor mejor) | +0,3127 | +0,6654 | +0,3526 |
| `fluency_NLL` (menor mejor) | 2,1774 | 2,1624 | -0,0150 |
| `train_mean_KL` | 0,0000 | 0,3199 | — |
| `closed_loop_GUI_sim` | — | 3/5 PASS | Window/Click/RightClick/Drag/Scroll/JEPA-Recovery |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Sobre el mundo JEPA: perdida de 1,1464 a 0,1549, `f_H=0,9970`, `erank_H=3,51`, sorpresa valida 0,0043 frente a fallida 0,0240 (5,53x). No hay comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,75 GB solo para pesos del modelo linguistico de 873M parametros (sin contar activaciones ni torre de vision). En cuantizacion 4 bits se situaria cerca de 0,5 GB de pesos, pero no se publican cuantizaciones oficiales.
- GPU recomendadas: el modelo se entreno en Tesla T4; para inferencia cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) y en A100/H100 sin problema.
- Cabe en GPU consumer: si, con amplio margen; tambien en memoria unificada de plataformas tipo Apple Silicon o en CPU con llama.cpp si se convirtiera a GGUF (no se proporciona GGUF oficial).
- Opciones de despliegue: vLLM, TGI y transformers son compatibles con la arquitectura Qwen3.5; llama.cpp/Ollama requieren conversion previa a GGUF. El `jepa_gui_world_model.pt` se carga como modulo PyTorch independiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwe-0.8b | 873.438.784 | no disponible | Computer use GUI + reflexion de codigo + JEPA | no disponible | Hugging Face (67 descargas, 1 like) |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | no disponible | Modelo base generalista con vision | no disponible | Hugging Face |
| Otros fine-tunes de Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar con alternativas de computer use de tamano similar (por ejemplo, modelos especializados en agentes GUI de 1 a 3B) porque no se han incluido datos de esos modelos.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio: no se puede asumir uso comercial sin verificar la licencia del modelo base Qwen3.5-0.8B y confirmar con el autor.
- No se declaran idiomas soportados ni longitud de contexto; el entrenamiento usa anclas en chino, ingles y Python, por lo que el rendimiento en castellano no esta evaluado.
- El entrenamiento se basa en acciones XML generadas por un JEPA, no en trazas reales de escritorio: el modelo puede sobreajustarse a la distribucion sintetica y fallar en interfaces reales.
- El closed-loop GUI sim solo pasa 3 de 5 pruebas (ventana, clic, clic derecho, arrastre, desplazamiento, recuperacion JEPA): la fiabilidad en bucle cerrado no esta garantizada.
- La `mean_KL` de 0,3199 respecto al modelo base indica una deriva moderada, pero no despreciable, en tareas generales; la `fluency_NLL` baja solo 0,0150, lo que sugiere preservacion parcial de fluidez pero no garantiza la ausencia de regresiones en tareas fuera del dominio.
- Riesgo de alucinacion en acciones GUI (por ejemplo, coordenadas o selectores inexistentes) y en reflexion de codigo; se recomienda validacion estricta del XML emitido antes de ejecutarlo.
- El repositorio pesa 15,8 GB para un modelo de 0,8B, muy por encima de lo esperable (mas de 17 GB de sobrecoste): puede contener checkpoints intermedios o artefactos de entrenamiento no documentados.
- La torre de vision se conserva pero no se documentan datos de vision entrenados: asumir capacidades visuales fiables seria un error.
- No hay resultados de benchmarks estandar ni comparativas independientes; las cifras son solo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mojoz/qwe-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper SADL referenciado: arXiv:2611.21596
- Repositorio `open_solved_jepa` (mencionado en la model card): no disponible como enlace directo en la informacion proporcionada
- Blog o demos: no disponibles
