# davolu/modcluster-section-builder-v32

## Resumen

ModCluster Section Builder v3.2 (nombre interno `section-gen-v32`) es un modelo de lenguaje pequeno (SLM) de 23,5 MB de pesos cuantizados, entrenado desde cero por el autor davolu (Noohra Innovate) para generar secciones de sitios web en HTML y CSS responsivos a partir de prompts en lenguaje natural y un sistema de diseno dado. Forma parte de ModCluster Website Studio y del SDK abierto `modcluster-sdk`, y su proposito es ejecutar inferencia 100 % offline directamente en el navegador, sin llamadas a servidor ni costes de API.

El modelo esta especializado en 16 tipos de seccion (hero, galerias con scroll, escenarios 3D, timelines, FAQs, footers, etc.) combinables con 4 variantes estructurales cada uno (64 composiciones base) y 72 slots semanticos independientes del sector. Se distribuye como un unico fichero de pesos cuantizados en int8 junto con el tokenizador y un manifiesto con checksum SHA-256. La informacion publica disponible no detalla arquitectura interna, numero de parametros ni longitud de contexto.

Su relevancia actual radica en el nicho de IA de navegador: un modelo de generacion de codigo HTML/CSS lo bastante pequeno para cargarse en un portatil o movil y producir marcado valido con variables CSS del sistema de diseno, sin post-procesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como small language model entrenado desde cero) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `section-gen-v32.int8.bin`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.int8.bin` (formato binario propio, no safetensors ni GGUF) + `tokenizer.json` + `manifest.json` |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero ("trained from scratch") de forma exclusiva para la generacion de secciones web creativas modernas. No se especifica el tipo de arquitectura (transformer, MoE, SSM o hibrida), el numero de parametros, el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se detalla si emplea decodificacion especulativa u otras optimizaciones de inferencia.

El diseno tecnico destacable es la especializacion por slots y tipos de seccion: el modelo trabaja con 72 slots semanticos agnosticos al sector industrial y con 16 tipos de seccion por 4 variantes estructurales (64 composiciones base), sin plantillas fijas. Los prompts se encadenan con un "Model 1 (Design System)" que aporta las variables de diseno, de modo que la salida del section builder hereda esas variables CSS. El modelo emite marcado HTML y CSS limpio con placeholders semanticos y ganchos automaticos para fotografia, video, 3D y coreografia de scroll, pensados para encajar con otros modelos complementarios de copywriting y showcase 3D.

## Capacidades

- Generacion de HTML y CSS responsivos para secciones de sitio web a partir de prompts en lenguaje natural.
- Generacion condicionada por un sistema de diseno (variables CSS heredadas de un modelo previo de design system).
- Cobertura de 16 tipos de seccion: heroes (cinema flight, vertical ascent, kinetic poster), escenarios de galeria con scroll, showcases 3D, matrices bento, timelines, grids de ofertas/precios, ribbons de prueba social, FAQs y footer.
- Control explicito de variante de layout (4 variantes estructurales por tipo de seccion).
- Salida con slots semanticos agnosticos al sector (72 slots) y ganchos automaticos para medios (fotografia, video, 3D, scroll).
- Inferencia 100 % offline en navegador (escritorio y movil).
- Soporte de worlds de diseno claros, oscuros y vibrantes.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Generacion de landing pages en el navegador sin servidor: el modelo produce el HTML/CSS de cada seccion a partir de un prompt y las variables del design system, ejecutandose en el cliente con 23,5 MB de pesos, lo que permite editar y previsualizar sin conexion y sin exponer datos del usuario.
- Prototipado rapido de sitios para agencias: con 16 tipos de seccion y 4 variantes de layout por tipo, un disenador puede recorrer combinaciones (hero, galeria, timeline, FAQ, footer) y obtener variantes estructurales distintas sin plantillas fijas.
- Herramientas de edicion web embebidas en aplicaciones de terceros: al ser un fichero binario de 23,5 MB y licencia Apache-2.0, puede integrarse en un SDK o en un editor WYSIWYG que genere secciones bajo demanda.
- Generacion de paginas para sectores muy distintos sin fuga de nicho: los 72 slots semanticos agnosticos permiten reutilizar el mismo modelo para ecommerce, estudio creativo o servicios profesionales sin reentrenar, segun la evaluacion del autor (16/16 sin fuga de nicho).
- Composicion con otros modelos en pipeline: el section builder emite ganchos para fotografia, video, 3D y scroll que consumen un copywriter y un showcase 3D, de modo que se puede orquestar un generador de sitios completo por etapas.
- Demos y entornos con privacidad estricta: al no requerir llamadas a API, encaja en contextos donde el contenido no puede salir del dispositivo (salud, legal, administracion publica) y en aplicaciones de escritorio Electron o PWA.
- Educacion y experimentacion con SLMs: su tamano y su proposito acotado lo hacen util como ejemplo de modelo especializado en generacion de codigo de interfaz ejecutable en navegador.

## Benchmarks y rendimiento

La model card reporta una evaluacion en vivo sobre 16 prompts abiertos no vistos, encadenando Model 1 (Design System) con Model 2 v2 (Section Builder) y sin post-procesado:

| Metrica | Resultado |
|---|---|
| Zero niche bleed | 16 / 16 |
| HTML valido y variables CSS del design system | 16 / 16 |
| Full section-type pass | 14 / 16 |
| Control explicito de variante de layout (Kinetic Poster Hero) | 4 / 4 layouts distintos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el unico dato es el tamano del fichero de pesos, 23,52 MB en int8, lo que sugiere un consumo de memoria muy reducido.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse en CPU dentro del navegador.
- Compatibilidad con GPU de consumo: si, segun el autor funciona en portatil y movil, aunque no se detallan modelos concretos (RTX 4090, A100, H100 no se mencionan).
- Opciones de despliegue: runtime propio de navegador de ModCluster Website Studio y SDK `modcluster-sdk`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Los modelos de generacion de codigo HTML/CSS orientados a navegador de tamano comparable (por ejemplo, SLMs especializados en front-end) no aparecen referenciados en la model card, por lo que no se puede establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado de forma explicita; la evaluacion del autor se limita a validez de HTML, adherencia al design system y fuga de nicho.
- Cobertura de tipos de seccion: en la evaluacion propia, 2 de 16 prompts no completaron el tipo de seccion solicitado ("Full Section-Type Pass: 14/16"), lo que indica fallos ocasionales en la generacion de secciones concretas.
- Contexto e idiomas: no se especifican longitud de contexto ni idiomas soportados; la model card esta en ingles y no confirma soporte multilingue.
- Formato de pesos propietario: el fichero `.int8.bin` no es safetensors ni GGUF, por lo que no es directamente portable a runtimes estandar (llama.cpp, vLLM, TGI).
- Dependencia de pipeline: el funcionamiento descrito asume el encadenado con el Model 1 de design system y el runtime de ModCluster; no se documenta su uso aislado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos del SDK y del servicio ModCluster Website Studio asociados.
- Repositorio vacio en Hugging Face: el tamano del repo aparece como 0.0 GB y las descargas y likes son 0, por lo que los ficheros pueden no estar publicados o no ser accesibles desde el hub en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-section-builder-v32
- Sitio del producto: https://modcluster.com
- SDK open source: https://github.com/davolu/modcluster-sdk
