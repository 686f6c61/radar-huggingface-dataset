# artificialpossum/Kroma-2-DT

## Resumen

Kroma 2 DT (Krea 2 Kroma Mix) es un checkpoint de difusion para generacion de imagenes desarrollado por el usuario artificialpossum, distribuido en Hugging Face. Se trata de un merge de multiples LoRA de la familia Krea 2 (incluyendo varias versiones de Kroma 2) fusionados sobre los modelos base Krea 2 Raw y Krea 2 Turbo, junto con LoRA extraidos del propio merge, todo optimizado especificamente para su uso en la aplicacion DrawThings.

El enfoque principal declarado por el autor es el fotorrealismo y la emulacion de medios analogicos y cinematograficos (aspecto de pelicula antigua), aunque el autor indica que el modelo puede realizar cualquier tarea que Krea 2 ya soporta. La version 6.4a se presenta como la ultima version prevista del modelo. El autor lo describe como una version "sin censura" de Krea 2 con un horizonte de conocimiento ampliado, sin mas detalle tecnico disponible al respecto.

El repositorio ocupa 292,0 GB e incluye checkpoints completos en formato safetensors (versiones Raw con Turbo integrado al 75 %, y version Turbo pura) junto con LoRA extraidos. No hay informacion publicada sobre dimension de contexto, parametros, idiomas ni licencia. El modelo esta orientado a un caso de uso muy especifico: inferencia local en DrawThings sobre Apple Silicon, no a texto ni a despliegues de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (checkpoint de generacion de imagenes); detalles de backbone no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion de imagenes; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints y LoRA) |
| Modelos base | Krea 2 Raw y Krea 2 Turbo |
| Version destacada | 6.4a (senalada por el autor como probable ultima version) |
| Tamano del repositorio | 292,0 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de red ni el proceso de entrenamiento original de Krea 2. Lo que si documenta es el metodo de produccion de esta variante: un merge de varios LoRA de la familia Krea 2 (incluidas distintas versiones de Kroma 2) fusionados sobre Krea 2 Raw y Krea 2 Turbo, y la extraccion posterior de LoRA a partir de ese merge. No se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o etapas de refuerzo.

Las variantes distribuidas son tres: un checkpoint completo con el 75 % de Turbo integrado sobre Raw, un checkpoint Turbo puro y un LoRA (`K2_KromaMix-v6.4a_s93_e95.safetensors`) pensado para aplicarse al 100 % de fuerza sobre Krea 2 Turbo o sobre Krea 2 Raw con un LoRA Turbo adicional. El autor proporciona tambien un LoRA Turbo extraido por el (`K2_Turbo-v9a_r256.safetensors`) para usar con Krea 2 Raw. La innovacion practica declarada es la compatibilidad optimizada con DrawThings, no una mejora arquitectonica.

## Capacidades

- Generacion de imagenes de texto a imagen con foco en fotorrealismo y estetica de medios analogicos (pelicula antigua, grano, color cinematografico).
- Generacion de imagenes en resoluciones de 1,5 a 2,0 megapixeles (p. ej. 1536x1024 o 1920x1280).
- Generacion rapida de borradores (drafting) en unos 10 pasos y refinamiento posterior con 22-25 pasos.
- Soporte de inferencia en 8-10 pasos en la variante Turbo.
- Compatibilidad con muestreadores TCD, Euler A Trailing y DDIM Trailing mediante la configuracion indicada por el autor.
- Capacidades heredadas de Krea 2: el autor indica que puede hacer cualquier cosa que Krea 2 puede hacer, pero no se enumeran capacidades concretas en la informacion disponible.
- No se mencionan: tool calling, modo thinking, vision por entrada, audio, agentes ni capacidades multilingues de texto.

## Casos de uso

- Generacion fotorrealista local en macOS: el checkpoint esta disenado para DrawThings, por lo que su escenario natural es la generacion de imagenes de alta calidad en local sobre Apple Silicon, sin depender de servicios en la nube.
- Prototipado rapido de imagenes: con 10 pasos de muestreo se obtiene un borrador aceptable que puede reevaluarse y refinarse a 22-25 pasos, lo que permite iterar sobre prompts con coste computacional bajo.
- Estetica analogica y de cine vintage: el foco declarado del merge en emular medios antiguos y pelicula analogica lo hace adecuado para proyectos de diseno grafico, portadas o material editorial que buscan ese acabado.
- Integracion de ajuste fino reutilizable: el LoRA `K2_KromaMix-v6.4a_s93_e95` puede aplicarse al 100 % sobre Krea 2 Turbo, lo que permite incorporar el estilo del merge a otros pipelines de Krea 2 sin cargar un checkpoint completo.
- Composicion con LoRA Turbo propio: el LoRA Turbo extraido por el autor permite combinar Krea 2 Raw con aceleracion Turbo y el LoRA KromaMix, util para quien ya disponga de Krea 2 Raw en su flujo de trabajo.
- Exploracion creativa sin restricciones tematicas: el autor lo presenta como una alternativa sin censura a Krea 2, lo que encaja en flujos de trabajo de investigacion o creacion artistica que requieren menor filtrado, siempre dentro de un uso legal y etico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas objetivas (FID, CLIP score, preferencias humanas ni comparativas cuantitativas) de esta version.

## Requisitos de hardware

- VRAM: no disponible en la informacion proporcionada. El repositorio pesa 292,0 GB, pero ese total incluye varios checkpoints y LoRA, no el peso de un unico archivo en memoria.
- GPU recomendadas: no disponibles. El autor no menciona GPU NVIDIA, AMD ni placas dedicadas.
- Encaje en GPU de consumo: no disponible como dato de VRAM. Si se indica que el uso previsto es DrawThings, aplicacion orientada a macOS y Apple Silicon con memoria unificada; las resoluciones recomendadas (1,5-2,0 MP) apuntan a equipos con memoria unificada amplia, pero no se da una cifra minima.
- Opciones de despliegue: DrawThings es el entorno documentado y soportado. No se menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo de imagen en el formato ofrecido.
- Latencia y throughput: no disponibles. El autor solo indica el numero de pasos considerado suficiente (8-10 en Turbo, 10 para borradores, 22-25 o 25-28 segun muestreador en la version Raw+Turbo), pero sin tiempos por imagen.
- Configuracion de muestreo indicada: guidance scale 1.0, shift 3.50 (3.0 por debajo de 1,5 MP), resolutionDependentShift en falso, stochasticSamplingGamma 0.1, sampler 9 (TCD) con 25 pasos para el ejemplo de 1280x1920.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Kroma Mix 6.4a (este) | Checkpoint de difusion + LoRA | Krea 2 Raw y Krea 2 Turbo | Fotorrealismo y estetica analogica, optimizado para DrawThings | no disponible | Hugging Face, repo de 292 GB |
| Krea 2 Raw | Modelo base de difusion | no disponible | Generacion de imagenes generalista | no disponible | Referenciado como modelo base |
| Krea 2 Turbo | Modelo base de difusion | no disponible | Generacion de imagenes acelerada (pocos pasos) | no disponible | Referenciado como modelo base |
| Kroma 2 (versiones previas) | LoRA / merge previo | Krea 2 | Variantes anteriores del mismo linaje | no disponible | Referenciado en la model card |

Para Krea 2 Raw y Krea 2 Turbo no se dispone de parametros, contexto ni rendimiento comparativo en la informacion proporcionada. No se identifican otros modelos comparables fuera de la familia Krea 2.

## Limitaciones y advertencias

- Licencia no disponible: el autor no especifica condiciones de uso. Antes de cualquier uso comercial o distribucion de imagenes generadas hay que confirmar los terminos de la licencia y de los modelos base Krea 2 de los que deriva.
- Ausencia total de datos tecnicos: no se publican parametros, arquitectura, datos de entrenamiento ni evaluaciones, lo que impide verificar afirmaciones sobre calidad o comportamiento.
- Modelo de difusion: no es un modelo de lenguaje; no sirve para texto, codigo, razonamiento ni tool calling.
- Riesgo de contenido inapropiado: el autor lo describe como una version "sin censura" de Krea 2, por lo que las salvaguardas de contenido son mas debiles que en el modelo original; es responsabilidad del usuario el filtrado y el cumplimiento legal.
- Inconsistencias de la aplicacion: el autor advierte de que DrawThings fuerza el muestreador a TCD Trailing al cambiar de modelo (que da resultados visualmente peores que TCD) y activa Hi-Res Fix por encima de 1536x1024, algo que no hace con los Krea 2 integrados. Hi-Res Fix no debe usarse con este modelo.
- Version discontinuada: el autor indica que la 6.4a sera previsiblemente la ultima version, por lo que no cabe esperar mantenimiento ni correcciones.
- Sesgos: no disponibles. No hay informacion sobre sesgos demograficos, esteticos o culturales del merge.
- Alucinacion: no es un concepto aplicable de forma directa a un modelo de difusion, pero no hay informacion sobre fidelidad al prompt ni sobre tasas de artefactos.
- LoRA antiguos: el autor recomienda precaucion con versiones anteriores de los LoRA ("use at your own peril").
- Idiomas: no disponible; el modelo no procesa prompts en idiomas documentados oficialmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/artificialpossum/Kroma-2-DT
- Checkpoint Krea 2 Kroma Mix v6.4a: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/Krea%202%20Kroma%20Mix%20v6.4a.safetensors
- Checkpoint Krea 2 Kroma Mix Turbo v6.4a: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/Krea%202%20Kroma%20Mix%20Turbo%20v6.4a.safetensors
- LoRA K2_KromaMix v6.4a: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/K2_KromaMix-v6.4a_s93_e95.safetensors
- LoRA Turbo extraido por el autor: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/K2_Turbo-v9a_r256.safetensors
- Spec de model cards de Hugging Face (referencia citada en la model card): https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1
- Documentacion de model cards de Hugging Face: https://huggingface.co/docs/hub/model-cards
