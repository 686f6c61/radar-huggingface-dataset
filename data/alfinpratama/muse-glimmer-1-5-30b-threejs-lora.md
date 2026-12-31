# alfinpratama/muse-glimmer-1.5-30b-threejs-lora

## Resumen

El modelo `alfinpratama/muse-glimmer-1.5-30b-threejs-lora` es un adaptador LoRA entrenado con QLoRA de 4 bits sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, especializado en la generación de escenas 3D autocontenidas en Three.js. Lo desarrolla el usuario alfinpratama y resuelve un problema muy concreto: producir archivos HTML de un solo archivo con `importmap` ESM (Three.js r170+), materiales PBR, shaders GLSL personalizados, tone mapping ACESFilmic y texturas y entornos 100 % procedurales, sin dependencias externas.

El adaptador tiene 104.792.064 parámetros entrenables sobre 29.881.418.752 del modelo base (un 0,35 %), con rango LoRA 16, `lora_alpha = 16` y `lora_dropout = 0`. Se entrenó sobre 10 escenas Three.js curadas de múltiples profesores, con longitudes de muestra entre 9.983 y 22.186 tokens, y una longitud máxima de secuencia de 24.576 tokens, lo que permite trabajar con bases de código largas sin truncar.

Su relevancia práctica radica en combinar contexto largo con una salida ejecutable de forma inmediata: el usuario obtiene código listo para abrir en el navegador. Es, según el propio autor, una prueba de concepto v1, por lo que la cobertura y la precisión en jerarquías complejas son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer del modelo base `meta-models/Muse-Glimmer-1.5-30B` |
| Parametros totales | 29.881.418.752 en el modelo base; 104.792.064 entrenables en el adaptador (0,35 %) |
| Parametros activos | No aplica (no es un modelo MoE, segun la informacion disponible) |
| Longitud de contexto | Hasta 24.576 tokens de secuencia maxima de entrenamiento |
| Tipos de cuantizacion | 4-bit QLoRA durante el entrenamiento; el adaptador se publica en precision completa (safetensors) y la base se carga en 4 bits via Unsloth (`bnb-4bit`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `peft`), repositorio de ~0,4 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas de atencion y MLP del modelo base, con rango LoRA 16, `lora_alpha = 16` y sin dropout. El entrenamiento usa QLoRA de 4 bits con `train_on_responses_only` y afecta solo a las capas de lenguaje: los modulos visuales no se ajustan (`finetune_vision_layers = False`). La suma de parametros entrenables es de 104.792.064 sobre los 29.881.418.752 del modelo base.

El dataset lo forman 10 escenas Three.js curadas de varios profesores, con muestras de entre 9.983 y 22.186 tokens, y `max_length = 24.576`. Los hiperparametros son: batch por dispositivo 1 con acumulacion de gradiente 4 (efectivo 4), 3 epocas (9 pasos), optimizador `adamw_8bit` en `bf16`, esquema coseno con `lr = 2e-4` y 2 pasos de calentamiento. El entrenamiento se ejecuto en 1 GPU NVIDIA A100-SXM4-40GB en Google Colab (CUDA 13.0) durante 472 s (unos 7,8 minutos), con Unsloth 2026.12.18, Transformers 5.27.1, TRL 1.20.0 y PEFT 0.21.2. La curva de perdida pasa de 0,7314 en el paso 1 a 0,4433 en el paso 3 (epoca 1) y 0,4008 en el paso 9 (epoca 3), con una media de 0,6239.

## Capacidades

- Generacion de codigo Three.js de un solo archivo HTML con `importmap` ESM de Three.js r170 o superior.
- Materiales PBR con `MeshPhysicalMaterial`: clearcoat, transmission, IOR, sheen.
- Texturas y mapas procedurales con `CanvasTexture` y `DataTexture`, sin URL de recursos externos.
- Entornos y luz indirecta con `PMREMGenerator` y `RoomEnvironment`.
- Shaders GLSL personalizados y sombras con `PCFSoftShadowMap`.
- Tone mapping ACESFilmic y postprocesado controlado con `UnrealBloomPass`.
- Uso de `InstancedMesh` para repetir geometria con eficiencia.
- Controles de camara con `OrbitControls` amortiguados.
- Modo de razonamiento configurable mediante `reasoning_effort` (`low`, `medium`, `high`) y uso de etiquetas think antes de emitir el codigo.
- Conversacional, con plantilla de chat compatible con `apply_chat_template` de Transformers.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Prototipado visual de escenas 3D: el modelo genera un HTML unico que se abre en el navegador y se puede iterar sobre el, sin instalacion de dependencias ni gestion de assets externos.
- Generacion de zocalos o fondos interactivos para paginas web: el codigo resultante es autocontenido, lo que simplifica el despliegue en cualquier hosting estatico.
- Material docente para shaders GLSL y PBR: el modelo puede servir de base para explicar tecnicas como tone mapping ACESFilmic o entornos PMREM a partir de escenas concretas.
- Automatizacion de pruebas de renderizado: al ser deterministico en estructura (HTML + importmap fijos), encaja en pipelines que renderizan la escena con un navegador headless para capturas.
- Generacion de entornos procedurales sin derechos de terceros: al no usar assets externos, evita problemas de licencias y derechos de imagen en material comercial.
- Exploracion de concepto de producto o mobiliario: escenas como lamparas, escritorios o articulos de decoracion permiten validar composicion, iluminacion y materiales antes de pasar a modelado manual.
- Iteracion sobre escenas existentes: con una ventana de 24.576 tokens se pueden introducir bases de codigo largas y pedir modificaciones concretas de materiales o iluminacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de entrenamiento suministrados son la curva de perdida: 0,7314 en el paso 1, 0,4433 en el paso 3 y 0,4008 en el paso 9, con una perdida media de 0,6239.

## Requisitos de hardware

- El adaptador pesa ~0,4 GB, pero el modelo base de ~30.000 millones de parametros domina el consumo de memoria.
- Con carga en 4 bits, la VRAM estimada ronda los 18-20 GB para el modelo base, mas el contexto: a 24.576 tokens el estado KV aumenta de forma notable, por lo que se recomienda una GPU de 40 GB o mas para secuencias completas.
- GPU recomendadas para entrenamiento o carga en 4 bits con contexto largo: NVIDIA A100 40 GB o H100 80 GB; el autor uso una A100-SXM4-40GB en Colab.
- En GPU de consumo: una RTX 4090 de 24 GB puede cargar la base en 4 bits con `max_new_tokens` moderado, pero no garantiza la ventana completa de 24.576 tokens sin offload. RTX 3090 (24 GB) queda en el mismo limite; GPUs de 12-16 GB no son suficientes para la base.
- Opciones de despliegue: el autor recomienda Unsloth (`FastModel.from_pretrained` con `load_in_4bit=True` y `offload_embedding=True`); tambien es compatible con la pila PEFT y Transformers, y con vLLM o llama.cpp para cuantizaciones del modelo base fusionado, aunque no se documenta en la model card.
- Ajustes de inferencia sugeridos: `max_new_tokens` entre 12.288 y 16.384, `temperature = 1.0`, `top_p = 0.95`, `top_k = 64` y `reasoning_effort` en `"low"` o `"medium"`.
- Latencia y throughput: no disponible (no se publican mediciones de inferencia).

## Comparativa con modelos similares

No hay datos de rendimiento ni de modelos comparables en la informacion disponible; la tabla recoge unicamente atributos verificables del propio adaptador y su base.

| Aspecto | muse-glimmer-1.5-30b-threejs-lora | Alternativas comparables |
|---|---|---|
| Tamano | ~30 B (base) + LoRA de 0,35 % | no disponible |
| Contexto | 24.576 tokens | no disponible |
| Dominio | Three.js, WebGL, GLSL, PBR | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | no disponible |

## Limitaciones y advertencias

- Es una prueba de concepto v1: se entreno sobre 10 escenas curadas, por lo que la diversidad de estilos y de tipos de objeto es acotada.
- Las jerarquias de objetos complejas y los desplazamientos espaciales exactos entre piezas pueden requerir ajustes manuales tras la generacion.
- Solo capas de texto: los modulos visuales no se ajustaron (`finetune_vision_layers = False`), de modo que no se debe esperar mejora alguna en tareas de imagen.
- Cobertura linguistica limitada al ingles; las peticiones en otros idiomas no estan soportadas de forma explicita.
- Riesgo de alucinacion en nombres de APIs, parametros de shaders o propiedades de materiales; conviene validar el codigo generado antes de llevarlo a produccion.
- Con `reasoning_effort = "high"` y un presupuesto bajo de `max_new_tokens`, el modelo puede consumir los tokens en el razonamiento y no llegar a emitir el HTML.
- El adaptador usa la licencia Apache 2.0 del modelo base, pero se recomienda revisar las condiciones de la base `meta-models/Muse-Glimmer-1.5-30B` antes de un uso comercial, ya que la informacion disponible no detalla la licencia del modelo base por separado.
- Sin benchmarks publicados, la calidad de la generacion no esta cuantificada frente a alternativas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alfinpratama/muse-glimmer-1.5-30b-threejs-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante cuantizada del base usada en el entrenamiento: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
