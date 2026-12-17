# creative-graphic-design/sawna

## Resumen

SAWNA (Space-Aware Noise Adjustment) es un método de generación de imágenes texto-a-imagen desarrollado por Ryugo Morita, Sho Kuno, Ryunosuke Tanaka, Rongzhi Li, Hoang Dai Dinh e Issey Sukeda, presentado en SIGGRAPH Posters 2025 y publicado bajo el identificador creative-graphic-design/sawna. No es un modelo con pesos entrenados propios, sino una técnica de inferencia sin entrenamiento (training-free) que se integra en el ecosistema diffusers y permite reservar regiones limpias dentro de una imagen generada para colocar posteriormente elementos de diseño como titulares, logotipos o etiquetas de producto.

El mecanismo consiste en desviar el muestreo de difusión fuera de cajas delimitadoras especificadas por el usuario mediante la mezcla del ruido inicial estándar con ruido desplazado dentro de máscaras latentes suavizadas mediante desenfoque, antes de que comience la eliminación de ruido. Funciona sobre Stable Diffusion 1.5, Stable Diffusion 2.1 y Stable Diffusion XL sin pesos adicionales, manteniendo la interfaz estándar de los pipelines de diffusers.

Su relevancia radica en que resuelve un problema práctico del diseño gráfico automatizado: la generación de espacio negativo controlado por coordenadas normalizadas (x1, y1, x2, y2) sin necesidad de reentrenar ni ajustar los checkpoints base, lo que reduce costes de cómputo y facilita la integración en flujos de trabajo de composición gráfica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión latente (hereda la del checkpoint base: SD 1.5, SD 2.1 o SDXL); método de ajuste de ruido sin entrenamiento |
| Parametros totales | No disponible (no hay pesos propios; depende del checkpoint base seleccionado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (condicionamiento por prompt de texto en inglés; no se especifica longitud máxima de tokens) |
| Tipos de cuantizacion | No disponible explícitamente; hereda las opciones del checkpoint base en diffusers (por ejemplo, fp16, fp32) |
| Idiomas soportados | Inglés (prompts en inglés) |
| Licencia | Apache-2.0 (los checkpoints base conservan su licencia y términos de acceso propios) |
| Formato de pesos | Código de pipeline personalizado para diffusers (sin checkpoints aprendidos); los checkpoints base se cargan desde el Hub en sus formatos habituales |

## Arquitectura y entrenamiento

SAWNA no entrena ni ajusta ningún modelo. Se apoya en la arquitectura de difusión latente de los checkpoints base soportados, cada uno con cuatro canales latentes y una escala espacial de factor ocho. SDXL utiliza además sus entradas estándar de condicionamiento de tamaño y recorte. El método actúa en la fase previa a la eliminación de ruido: combina el ruido inicial estándar con ruido desplazado dentro de máscaras latentes suavizadas mediante desenfoque, guiando el muestreo fuera de las cajas delimitadoras indicadas por el usuario.

Los checkpoints base soportados son Stable Diffusion 1.5 (tamaño por defecto 512 × 512, revisión 451f4fe16113bff5a5d2269ed5ad43b0592e9a14), Stable Diffusion 2.1 (768 × 768, revisión bb2154823665391b4fb29b0b9cf82a198964ee05) y Stable Diffusion XL (1024 × 1024, revisión 462165984030d82259a11f4367a4eed129e94a7b). El pipeline personalizado se distribuye como código en el repositorio creative-graphic-design/sawna, con la revisión del código configurable mediante la variable SAWNA_CODE_REVISION. El desplazamiento de canal compartido TKG-DM es una dependencia en tiempo de ejecución. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, ya que el método no realiza entrenamiento.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada por prompt en inglés.
- Reserva de regiones limpias (espacio negativo) mediante cajas delimitadoras normalizadas (x1, y1, x2, y2) para titulares, logotipos, etiquetas de producto u otros elementos de composición.
- Compatibilidad con tres checkpoints base: Stable Diffusion 1.5, Stable Diffusion 2.1 y Stable Diffusion XL.
- Integración con la interfaz estándar de pipelines de diffusers (SAWNAStableDiffusionPipeline y SAWNAStableDiffusionXLPipeline).
- Control de la intensidad del desplazamiento de ruido y del ancho de desenfoque de las máscaras latentes.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No ofrece modo de pensamiento (thinking), visión, audio ni otras modalidades distintas de la generación de imagen.
- Capacidad multilingüe limitada al inglés en los prompts.

## Casos de uso

- Carteles y pósters con titular reservado: el pipeline permite definir una caja normalizada donde se fuerza espacio negativo, de modo que el diseñador puede superponer después un titular sin que el modelo haya generado elementos visuales en esa zona. Es adecuado porque el ajuste de ruido actúa antes de la eliminación de ruido y reduce la probabilidad de contenido en la región reservada.
- Banners publicitarios con logotipo: se reserva una región para la marca y se genera el fondo con el checkpoint SDXL a 1024 × 1024, aprovechando la mayor resolución del modelo base para composiciones de gran formato.
- Etiquetas de producto en packaging: se define la caja donde irá la etiqueta y se genera el resto de la imagen del envase, facilitando la integración posterior de texto y códigos de barras en la zona limpia.
- Generación de borradores para revisión editorial: el pipeline devuelve un resultado estándar de diffusers que puede revisarse y editarse como activo preliminar antes de publicar, con la región reservada inspeccionable.
- Automatización de composición gráfica en pipelines de diseño: al mantener la interfaz estándar de diffusers, puede encadenarse con herramientas de composición que inserten texto o gráficos en las coordenadas reservadas.
- Experimentación académica en generación controlada: el método permite comparar configuraciones de desplazamiento de ruido, ancho de desenfoque y coordenadas de caja registrando revisión base, scheduler, semilla y precisión, lo que facilita estudios reproducibles sobre espacio negativo en difusión.
- Prototipado rápido de plantillas visuales: para equipos que necesitan generar fondos con zonas libres para contenido variable (por ejemplo, promociones con texto cambiante) sin reentrenar modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del checkpoint base. Como referencia general de los checkpoints soportados, SD 1.5 a 512 × 512 suele requerir del orden de 4-8 GB en fp16, SD 2.1 a 768 × 768 del orden de 6-10 GB y SDXL a 1024 × 1024 del orden de 8-12 GB o más según precisión y optimizaciones; estos valores son estimaciones generales y no cifras publicadas por el autor.
- GPU recomendadas: no especificadas por el autor; por el tipo de checkpoint base, caben en GPU consumer como RTX 3060, RTX 4070, RTX 4090 para SD 1.5 y SD 2.1, y en RTX 4090 o GPU de datacenter (A100, H100) para SDXL con mayor comodidad.
- Compatibilidad con GPU consumer: sí, al menos para SD 1.5 y SD 2.1 en configuraciones habituales de fp16; SDXL requiere GPU con más VRAM o técnicas de ahorro de memoria.
- Opciones de despliegue: pipelines personalizados de diffusers (SAWNAStableDiffusionPipeline y SAWNAStableDiffusionXLPipeline) con dependencia en tiempo de ejecución de TKG-DM; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SAWNA (este) | Método de ajuste de ruido sin entrenamiento sobre SD 1.5 / 2.1 / SDXL | Sin pesos propios | 512×512, 768×768, 1024×1024 según base | Sin benchmarks publicados | Apache-2.0 (código); checkpoints base con su licencia | Hugging Face (código) y GitHub |
| Stable Diffusion 1.5 | Modelo de difusión texto-a-imagen | No disponible en la información | 512×512 | No disponible en la información | Licencia propia del checkpoint base | Hugging Face (mirror) |
| Stable Diffusion 2.1 | Modelo de difusión texto-a-imagen | No disponible en la información | 768×768 | No disponible en la información | Licencia propia del checkpoint base (repositorio deprecado) | Hugging Face (mirror comunitario) |
| Stable Diffusion XL | Modelo de difusión texto-a-imagen | No disponible en la información | 1024×1024 | No disponible en la información | Licencia propia del checkpoint base | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de parámetros de los checkpoints base en la información proporcionada; la comparativa se limita a aspectos de tipo, resolución y licencia.

## Limitaciones y advertencias

- SAWNA no garantiza una región vacía: las cajas delimitan el ajuste del ruido inicial, pero no imponen una restricción estricta de píxeles durante toda la eliminación de ruido.
- No garantiza la colocación de un sujeto concreto ni los derechos sobre el contenido generado.
- No añade garantías de seguridad ni sustituye la revisión específica del checkpoint base.
- El comportamiento de generación hereda los datos de entrenamiento, limitaciones, licencia y términos de acceso del checkpoint base seleccionado.
- Los resultados varían según la revisión del checkpoint, el scheduler, las versiones de runtime, el dispositivo, la precisión y los ajustes de generación.
- Los prompts están orientados al inglés; no se documenta soporte multilingüe.
- El checkpoint Dreamlike del Space original queda fuera del alcance del paquete.
- La licencia Apache-2.0 aplica al código del método; los checkpoints base conservan sus propias licencias y condiciones de acceso, que deben revisarse para uso comercial.
- Se recomienda registrar revisión base, configuración de scheduler, coordenadas de caja, desplazamiento objetivo, ancho de desenfoque, semilla, precisión y ajustes de inferencia al comparar resultados, y revisar cada imagen en busca de artefactos y contenido no deseado antes de usarla en un diseño.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible; se heredan los del checkpoint base.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/sawna
- Paper (DOI): https://doi.org/10.1145/3721250.3743023
- Presentación en SIGGRAPH 2025: https://s2025schedule.siggraph.org/index.html?post_type=page&p=14&id=pos_281&sess=sess439.html
- Space de referencia (EQUES): https://huggingface.co/spaces/EQUES/Space-Aware_Text-to-Image_Generation/tree/e0a8f843a0b4e62c0650b03d5f335271ecb36d0b
- Dependencia TKG-DM: https://github.com/creative-graphic-design/design-generators/tree/main/models/tkg-dm
- Código del paquete: https://github.com/creative-graphic-design/design-generators/tree/main/models/sawna
- Documentación de diffusers: https://huggingface.co/docs/diffusers/index
