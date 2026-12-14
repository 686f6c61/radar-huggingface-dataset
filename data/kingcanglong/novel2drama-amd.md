# kingcanglong/Novel2Drama-AMD

## Resumen

Novel2Drama-AMD es un pipeline de generacion automatica de video (text-to-video) orientado a transformar novelas de texto en cortometrajes o "short dramas" con doblaje y subtitulos. No se trata de un modelo de lenguaje o de difusion entrenado desde cero, sino de una aplicacion de escritorio con interfaz grafica para Windows que orquesta distintos componentes (generacion de imagenes de referencia, generacion de video por lotes, sintesis de voz y montaje de subtitulos) sobre ComfyUI. Lo desarrolla el autor independiente kingcanglong (github: canglongfei, Bilibili: 弑神者十香) y se distribuye bajo licencia MIT.

Su rasgo diferencial es la optimizacion especifica para GPUs AMD de la serie RX 7900XT/XTX sobre ROCm, integrando aceleracion de atencion dispersa (SLA sparse acceleration) y Flash Attention para RDNA3. El objetivo es reducir el consumo de VRAM y acelerar la generacion en hardware AMD, un terreno tradicionalmente menos cubierto que el de NVIDIA en el ecosistema de difusion y video generativo.

El repositorio de Hugging Face es unicamente un punto de distribucion y presentacion; la aplicacion real es local y no se ejecuta en navegador. La model card remite al repositorio de GitHub para descargar el codigo fuente y la documentacion detallada en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline orquestado sobre ComfyUI (difusion para imagen/video + TTS); no es un unico modelo entrenado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (documentacion en chino; interfaz orientada a ese idioma) |
| Licencia | MIT |
| Formato de pesos | no disponible (depende de los modelos ComfyUI subyacentes) |

## Arquitectura y entrenamiento

El proyecto no publica un modelo con pesos propios ni detalla un proceso de entrenamiento. Se describe como un pipeline end-to-end que encadena varias etapas: parseo del texto de la novela, generacion de imagenes de referencia, generacion de video por lotes a partir de un fichero `shots.json` de planos, sintesis de voz (TTS) para el doblaje y ensamblado final de video con subtitulos. La capa de generacion descansa sobre ComfyUI, por lo que la calidad y las caracteristicas dependen de los modelos de difusion y de audio que el usuario configure en cada nodo.

La innovacion tecnica declarada se centra en el rendimiento sobre AMD: integracion de SLA sparse acceleration y Flash Attention para RDNA3, con el objetivo de acelerar la generacion y reducir el uso de VRAM en las RX 7900XT/XTX. Tambien incorpora un monitor de hardware (TempGuard) para evitar cuelgues por sobrecalentamiento en ejecuciones por lotes prolongadas, proteccion facial, superresolucion y nitidez. No se aportan datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto mediante un flujo automatizado de planos definidos en JSON.
- Generacion de imagenes de referencia a partir del texto de la novela.
- Sintesis de voz (TTS) para doblaje automatico de las escenas.
- Generacion y ensamblado automatico de subtitulos.
- Proteccion facial y superresolucion/nitidez en el postprocesado de imagen.
- Monitorizacion de temperatura (TempGuard) durante ejecuciones por lotes.
- Interfaz grafica de escritorio con botones secuenciales, sin necesidad de cablear nodos de ComfyUI manualmente.
- Optimizacion especifica para GPUs AMD RX 7900XT/XTX sobre ROCm.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni modo thinking, al no ser un modelo de lenguaje conversacional.

## Casos de uso

- Produccion de short dramas a partir de novelas: el pipeline convierte un texto narrativo en una secuencia de planos, genera cada clip y lo ensambla con doblaje y subtitulos, adecuado para creadores que quieren prototipar adaptaciones audiovisuales sin equipo de produccion.
- Creacion de contenido para redes sociales: generacion por lotes de clips cortos con voz y subtitulos a partir de guiones o relatos, aprovechando la automatizacion de extremo a extremo.
- Prototipado de storyboards animados: usar la generacion de imagenes de referencia y los planos JSON para previsualizar una secuencia antes de una produccion real.
- Doblaje y localizacion de escenas: la etapa de TTS permite generar pistas de voz para clips ya producidos y anadir subtitulos de forma automatica.
- Experimentacion con video generativo en hardware AMD: sirve como banco de pruebas para flujos de difusion sobre ROCm con aceleracion RDNA3, un nicho con menos herramientas que NVIDIA.
- Formacion y demostraciones tecnicas: la GUI facilita mostrar el flujo completo novela-a-video en talleres o clases sin exigir conocimientos de ComfyUI.
- Automatizacion de series por lotes: el modo batch con `shots.json` y la proteccion termica permiten dejar ejecuciones largas desatendidas en una estacion con RX 7900XT/XTX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras de velocidad y reduccion de VRAM en RX 7900XT/XTX gracias a SLA sparse acceleration y Flash Attention RDNA3, pero no aporta cifras concretas (FPS, segundos por clip, VRAM pico).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica; el proyecto esta optimizado para el entorno de memoria de la RX 7900XT (20 GB) y XTX (24 GB).
- GPU recomendadas: AMD Radeon RX 7900XT y RX 7900XTX (objetivo declarado). Otras GPUs no se documentan.
- Compatibilidad con GPU de consumo: si, en la serie RX 7900XT/XTX; el soporte para otros modelos AMD o NVIDIA no se detalla.
- Sistema operativo: aplicacion local para Windows, arrancada mediante un fichero `.bat`.
- Opciones de despliegue: aplicacion de escritorio sobre ComfyUI con ROCm; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Optimizacion de hardware | Licencia | Disponibilidad |
|---|---|---|---|---|
| Novel2Drama-AMD | Pipeline novela-a-video sobre ComfyUI | AMD RX 7900XT/XTX (ROCm, RDNA3) | MIT | Hugging Face + GitHub |
| Flujos ComfyUI genericos de text-to-video | Pipeline sobre ComfyUI | Habitualmente CUDA/NVIDIA | Segun nodos | Ecosistema ComfyUI |
| Herramientas comerciales de novela-a-video | Producto cerrado | No transparente | Propietaria | SaaS |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas concretas; la comparativa anterior es cualitativa segun la informacion disponible.

## Limitaciones y advertencias

- No es un modelo con pesos propios: la calidad final depende de los modelos de difusion, video y TTS que el usuario configure en ComfyUI.
- Solo se ejecuta como aplicacion local de Windows; no funciona en navegador ni se ofrece como servicio alojado.
- Optimizacion centrada en RX 7900XT/XTX; el comportamiento en otras GPUs AMD o en NVIDIA no esta documentado.
- La documentacion detallada esta en chino, lo que puede dificultar la adopcion a usuarios no sinohablantes.
- Riesgo de alucinacion y de artefactos visuales o de audio inherente a los modelos generativos subyacentes; no se documentan evaluaciones de calidad.
- El autor prohibe explicitamente empaquetar y vender comercialmente el codigo del proyecto, pese a la licencia MIT; conviene revisar las condiciones antes de un uso comercial o de servicios de despliegue.
- No se detallan sesgos, cobertura idiomatica del TTS ni limites de longitud de texto de entrada.
- Requiere ejecuciones largas por lotes; el propio proyecto incluye proteccion termica, lo que sugiere riesgo de sobrecalentamiento en estaciones no adecuadas.

## Enlaces

- Hugging Face: https://huggingface.co/kingcanglong/Novel2Drama-AMD
- GitHub (codigo fuente y documentacion): https://github.com/canglongfei/Novel2Drama-AMD
- Documentacion en chino: README_中文.md dentro del repositorio de GitHub
- ComfyUI (framework subyacente): https://github.com/comfyanonymous/ComfyUI
