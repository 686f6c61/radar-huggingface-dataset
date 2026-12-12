# heathcliff01/Kaloscope-style-adapter

## Resumen

Kaloscope Style Adapter es un conjunto de adaptadores de estilo independientes para modelos de generación de imágenes texto-a-imagen. Lo desarrolla el autor independiente heathcliff01 (laboratorio Chenkin-x) y resuelve un problema concreto: separar el estilo visual del contenido en el prompt. En lugar de repetir nombres de artistas o descripciones estilísticas dentro del prompt de contenido, el adaptador recibe una condición de estilo separada, ya sea un nombre de artista, una mezcla ponderada de varios o una imagen de referencia codificada en 256 dimensiones.

El repositorio publica tres variantes de adaptador, una por cada modelo base compatible: Krea-2-Raw, Krea-2-Turbo y MOSS-Image-Base. Cada adaptador tiene 13,31 millones de parámetros y pesa unos 50,8 MiB en safetensors, con la excepción del adaptador MOSS antiguo (step8500) de 7,02 M. No son modelos independientes ni LoRA convencionales: requieren el modelo base correspondiente, su text encoder y su VAE, además de los nodos de inferencia para ComfyUI mantenidos aparte.

La relevancia actual está en la biblioteca de estilos que acompaña a los adaptadores, con 44.129 artistas indexados, búsqueda por nombre, alias verificados y sintaxis de mezcla relativa entre artistas. El proyecto está en desarrollo activo: la versión MOSS B8 step17000 se publicó el 26 de octubre de 2026, tres días después de la creación del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de estilo sobre modelos de difusión texto-a-imagen (no es un transformer autónomo; se acopla a Krea-2-Raw, Krea-2-Turbo o MOSS-Image-Base) |
| Parametros totales | 13,31 M por adaptador (7,02 M en el adaptador MOSS antiguo step8500) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la resolución de trabajo de los ejemplos es 1024×1024) |
| Tipos de cuantizacion | No disponible para el adaptador; los ejemplos usan pesos BF16 y una base local INT8 ConvRot |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | component-specific-upstream-licenses (licencias específicas de cada componente upstream; ver LICENSE.md) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador inyecta una condición de estilo en el proceso de difusión del modelo base. La variante MOSS B8 emplea 8 bancos de adaptadores compartidos con dimensión D256, lo que permite combinar estilos de distintos artistas con pesos relativos, por ejemplo la sintaxis `fkey, (rolua:0.8)`. Cuando no se especifica peso, la mezcla es equitativa; el peso representa una proporción de mezcla de características, no un porcentaje perceptible de estilo. El codificador de referencia artist-v1 transforma una imagen en un vector de 256 dimensiones que actúa como condición de estilo.

El entrenamiento se documenta por número de pasos y checkpoints: el adaptador MOSS B8 tiene versiones en step10000 y step17000, y el adaptador MOSS antiguo en step8500. La actualización a step17000, según el autor, mejora la discriminación entre estilos de distintos artistas y corrige imágenes oscuras o borrosas. No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, que en cualquier caso no aplican a un adaptador de estilo de difusión.

## Capacidades

- Transferencia de estilo por nombre de artista: invoca un prototipo de estilo de la biblioteca de 44.129 artistas con búsqueda por nombre, corrección de erratas y alias verificados.
- Mezcla multi-artista: combina características de varios artistas con pesos relativos; admite sintaxis de peso explícito o mezcla equitativa.
- Estilo por imagen de referencia: codifica una imagen en un vector de 256 dimensiones que condiciona el estilo de la nueva generación.
- Generación texto-a-imagen condicionada: el prompt de contenido describe qué se dibuja y el adaptador decide cómo se dibuja.
- Independencia entre contenido y estilo: elimina la necesidad de incrustar nombres de artistas en el prompt de contenido.
- Integración con ComfyUI: nodos de inferencia propios, con flujos de trabajo de interfaz y API incluidos en el repositorio.
- Compatibilidad con tres bases: Krea-2-Raw, Krea-2-Turbo y MOSS-Image-Base, con biblioteca de estilos y codificador de referencia reutilizables entre checkpoints.
- Idiomas de prompt: chino e inglés.

## Casos de uso

- Dirección de arte con estilo fijo: un estudio define un estilo de marca mediante un nombre de artista o una imagen de referencia y lo aplica a todas las generaciones de una campaña, manteniendo el prompt de contenido libre de ruido estilístico.
- Exploración de mezclas de estilo: ilustradores combinan dos o tres artistas con pesos relativos para encontrar direcciones visuales nuevas antes de fijar una guía de estilo definitiva.
- Prototipado rápido en ComfyUI: los flujos de trabajo incluidos permiten validar un pipeline completo a 512 px antes de escalar a 1024×1024, con parámetros de CFG, guidance y strength ya calibrados por variante.
- Consistencia entre checkpoints: al reutilizar la biblioteca artist-v1 y el codificador de referencia entre Krea-2-Raw, Krea-2-Turbo y MOSS-Image-Base, un equipo puede migrar de base sin rehacer su catálogo de estilos.
- Generación de variantes controladas: con seed fija y strength 0,8 frente a 1,0 se producen comparativas reproducibles de una misma escena bajo distintos estilos, útil para revisiones con clientes.
- Integración en pipelines automatizados: los flujos API del repositorio permiten encadenar el adaptador en procesos por lotes de generación de imágenes con condición de estilo externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor presenta únicamente galerías comparativas cualitativas (27 salidas y 5 imágenes de referencia en el checkpoint step10000; pares de 10.000 frente a 17.000 pasos para 6 artistas en step17000), generadas a 1024×1024 con Euler 25 pasos, CFG 3, style guidance 6, strength 1 y shift 5, y advierte expresamente que no constituyen una evaluación exhaustiva de calidad o generalización.

## Requisitos de hardware

- VRAM estimada para el adaptador: despreciable por sí mismo (50,8 MiB en safetensors); el consumo real lo determina el modelo base de difusión, su text encoder y su VAE.
- GPU recomendadas: no disponibles de forma explícita en la información; el autor reporta pruebas locales con base INT8 ConvRot, lo que sugiere viabilidad en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la documentación; depende enteramente del modelo base elegido.
- Opciones de despliegue: ComfyUI mediante los nodos de inferencia Kaloscope Style Adapter (requiere versión reciente con soporte de 8 bancos para MOSS B8; la v3.0.0 no garantiza compatibilidad). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptador.
- Latencia y throughput: no disponibles.
- Instalación: script `install_models.py` con opción `--variant raw|turbo|moss|all` y `--with-encoder`; los pesos se copian a `ComfyUI/models/kaloscope_adapters/`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaloscope Style Adapter | Adaptador de estilo para difusion | 13,31 M | 1024×1024 en ejemplos | Especifica por componente upstream | Hugging Face + ComfyUI |
| LoRA de estilo convencional | Ajuste fino de bajo rango | Variable, tipicamente mayor | Depende del base | Depende del base y del autor | Amplia |
| IP-Adapter | Adaptador de imagen de referencia | No disponible en esta informacion | Depende del base | Depende del base | Amplia |

La diferencia funcional frente a un LoRA de estilo es que Kaloscope separa explícitamente la condición de estilo del prompt de contenido y ofrece una biblioteca indexada de 44.129 artistas con mezcla ponderada, algo que un LoRA convencional no proporciona de serie. No se dispone de datos de rendimiento comparativo con IP-Adapter ni con LoRA para cuantificar la diferencia de calidad.

## Limitaciones y advertencias

- No es un modelo independiente: sin el modelo base correspondiente (Krea-2-Raw, Krea-2-Turbo o MOSS-Image-Base), su text encoder y su VAE, el adaptador no genera nada.
- Licencia de componentes upstream: el uso comercial queda sujeto a las licencias de cada modelo base, text encoder y VAE, que deben revisarse por separado en LICENSE.md.
- Compatibilidad frágil: MOSS B8 exige nodos de inferencia recientes con soporte de 8 bancos; versiones anteriores como la v3.0.0 no garantizan funcionamiento.
- El script de instalación con `--variant moss` sigue instalando por defecto step10000; para usar step17000 hay que descargarlo y seleccionarlo manualmente en el flujo de trabajo.
- Riesgo de sesgo: la biblioteca de estilos se construye a partir de nombres de artistas, lo que puede reproducir sesgos de representación y plantea cuestiones de atribución de estilo.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar detalles incoherentes, anatomía incorrecta o texto ilegible, especialmente fuera de las resoluciones y parámetros de ejemplo.
- Idiomas limitados a chino e inglés; no se documenta soporte de otros idiomas en los prompts.
- Evaluación cualitativa únicamente: las galerías del autor no son benchmarks y no permiten extrapolar calidad o generalización a otros dominios.
- Repositorio con 0 descargas y 24 likes en el momento de la consulta: proyecto joven, sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heathcliff01/Kaloscope-style-adapter
- Nodos de inferencia para ComfyUI: https://github.com/Chenkin-x/Kaloscope-Style-adapter-Comfyui
- Código de entrenamiento: https://github.com/Chenkin-x/Kaloscope-adapter-trainer
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Krea-2 en formato ComfyUI: https://huggingface.co/Comfy-Org/Krea-2
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- MOSS-Image en formato ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Pesos step17000: models/Kaloscope-MOSS-B8-D256-step17000.safetensors (dentro del repositorio de Hugging Face)
- Pesos step10000: models/Kaloscope-MOSS-B8-D256-step10000.safetensors (dentro del repositorio de Hugging Face)
- Flujos de trabajo MOSS B8: workflows/moss-b8-step10000 (dentro del repositorio de Hugging Face)
- Notas de la actualización step10000: updates/2026-10-25-moss-b8-step10000.md (dentro del repositorio de Hugging Face)
