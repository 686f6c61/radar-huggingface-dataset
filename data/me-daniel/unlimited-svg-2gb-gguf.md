# Me-Daniel/Unlimited-SVG-2GB-GGUF

## Resumen

Unlimited-SVG es un modelo multimodal desarrollado por Baidu que convierte imagenes en graficos vectoriales SVG editables. La version aqui descrita es una cuantizacion GGUF publicada por el usuario Me-Daniel bajo el identificador `Me-Daniel/Unlimited-SVG-2GB-GGUF`, pensada para su uso con llama.cpp. El modelo parte de `baidu/Unlimited-SVG` y conserva la tarea original: recibir una imagen (y opcionalmente texto) y generar el codigo SVG que la reproduce.

El modelo original cuenta con aproximadamente 2.934 millones de parametros (unos 2,9 mil millones) y una arquitectura de mezcla de expertos (MoE) segun se deduce de la model card, que menciona "64 routed experts per layer" y "704 experts" en total, junto con dos expertos compartidos por capa. La cuantizacion publicada ocupa unos 1,95 GB para el modelo de texto y 0,87 GB adicionales para el proyector de vision (`mmproj`), lo que permite ejecutarlo en hardware de consumo.

La relevancia de esta ficha radica en que se trata de una cuantizacion optimizada especificamente para la tarea de image-to-SVG, con una metodologia de calibracion que incluye las imagenes en el prompt (no solo texto SVG), lo que segun el autor reduce la divergencia respecto al modelo original en comparacion con otras cuantizaciones del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con proyector de vision; transformer multimodal image-text-to-text |
| Parametros totales | 2.934.734.080 (aprox. 2,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona prompts de hasta 8.192 tokens y un tope de 12.288 tokens en pruebas de dibujo) |
| Tipos de cuantizacion | GGUF cuantizado (mezcla de Q4, Q5_K, Q8_0 segun capa; archivo de 1,95 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base `baidu/Unlimited-SVG` emplea una arquitectura de mezcla de expertos con 64 expertos enrutados por capa y dos expertos compartidos, ademas de un proyector de vision que procesa la imagen de entrada. La model card de la cuantizacion indica que el proyector de vision requiere una unica vista de 2048 x 2048, tal como la alimenta el codigo original de Baidu. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta cuantizacion reside en su estrategia de bits mixtos: los 64 expertos enrutados por capa se cuantizan a 4-5 bits, mientras que la atencion y los dos expertos compartidos se mantienen a 8 bits por ser 30-60 veces mas sensibles por GB ahorrado. Ademas, la matriz de importancia (imatrix) se calculo incluyendo la imagen en el prompt, de modo que los tokens de vision alcanzan todos los expertos y los 704 expertos reciben datos de calibracion suficientes. Segun el autor, esto reduce la KL un 13% respecto a una imatrix construida solo con texto SVG.

## Capacidades

- Generacion de codigo SVG a partir de una imagen de entrada (image-to-SVG).
- Redibujo de iconos, emoji, graficos de barras, diagramas tecnicos y fotografias como SVG editable.
- Procesamiento multimodal image-text-to-text: acepta imagen y texto en el prompt.
- Generacion de SVG valido y cerrado en la mayoria de casos (45 de 55 SVGs validos en las pruebas del autor con decodificacion greedy).
- Soporte de conversacion multi-turno segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se dispone de informacion sobre tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Conversion de iconos y logotipos a SVG editable: el modelo recibe un icono rasterizado y genera el codigo SVG correspondiente, lo que permite a disenadores modificar colores, trazos y formas sin redibujar manualmente. Es adecuado porque en las pruebas del autor los iconos obtienen la KL mas baja (0.006).
- Digitalizacion de diagramas tecnicos y planos acotados: a partir de una imagen de un diagrama con cotas, el modelo produce un SVG con las formas y etiquetas, util para documentacion tecnica o manuales. La model card advierte de que pueden aparecer marcas sueltas en los bordes.
- Recreacion de graficos estadisticos como SVG: el modelo convierte graficos de barras o tartas en SVG editable, lo que facilita su inclusion en informes o presentaciones con estilos corporativos. En las pruebas, los graficos son el tipo de imagen con mayor divergencia (KL 0.021), por lo que requiere revision.
- Generacion de ilustraciones vectoriales a partir de fotografias: el modelo simplifica fotografias en dibujos vectoriales, adecuado para ilustraciones de baja fidelidad o estilizadas. La KL en fotos es la mas baja (0.005), aunque la fidelidad al original es limitada por naturaleza.
- Automatizacion de pipelines de diseno: integrado en llama.cpp, puede formar parte de un flujo que reciba imagenes de entrada y produzca archivos SVG para su posterior edicion en Inkscape o Illustrator, gracias a su formato GGUF y su bajo requisito de memoria.
- Prototipado rapido en entornos con hardware limitado: al ocupar 1,95 GB el modelo de texto mas 0,87 GB el proyector, puede ejecutarse en equipos de consumo para experimentar con conversion image-to-SVG sin depender de servicios en la nube.
- Educacion y demostraciones de modelos multimodales: su tamano reducido y licencia MIT lo hacen util para ensenar tecnicas de cuantizacion y modelos MoE en entornos academicos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del autor de la cuantizacion, que mide la divergencia KL respecto al modelo BF16 original sobre 30 imagenes de prueba (iconos, emoji, graficos sinteticos, diagramas y fotografias de Wikimedia). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Este archivo (1,95 GB) | Synchopate MaxQ-4bit (1,91 GB) | Xylolabs Q4_K_M (1,95 GB) | Xylolabs Q5_K_M (2,22 GB) | Synchopate MaxQ (2,38 GB) |
|---|---|---|---|---|---|
| KL en graficos | 0,021 | 0,040 | 0,087 | 0,026 | 0,009 |
| KL en diagramas | 0,012 | 0,019 | 0,059 | 0,014 | 0,004 |
| KL en emoji | 0,009 | 0,014 | 0,039 | 0,011 | 0,003 |
| KL en iconos | 0,006 | 0,017 | 0,035 | 0,011 | 0,002 |
| KL en fotos | 0,005 | 0,006 | 0,018 | 0,006 | 0,001 |
| Concordancia top-1 con BF16 | 95,9% | 95,8% | 93,7% | 95,8% | 98,1% |

En la prueba de dibujo autonomo sobre 55 imagenes, este archivo genero 45 SVGs validos con una similitud media SSIM de 0,765, frente a 43 SVGs validos y 0,735 de BF16, y 42 SVGs validos y 0,714 de Xylolabs Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,95 GB para el modelo de texto cuantizado mas 0,87 GB para el proyector de vision, lo que suma unos 2,8 GB en total (sin contar el contexto KV).
- Cabe en GPUs de consumo: si, en tarjetas con 4 GB o mas de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB; para mayor comodidad, 6-8 GB permiten contextos mas largos. En entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Opciones de despliegue: llama.cpp (libreria principal), Ollama (si se empaqueta el GGUF), y cualquier frontend compatible con GGUF. El proyector `mmproj` debe cargarse junto al modelo de texto.
- Latencia y throughput: no disponibles. La model card menciona que en pruebas de dibujo se alcanzo el tope de 12.288 tokens en algunos casos, lo que sugiere generaciones largas para imagenes complejas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Me-Daniel/Unlimited-SVG-2GB-GGUF | ~2,9 mil millones (MoE) | no disponible | GGUF | MIT | Cuantizacion optimizada con imatrix basada en imagenes; 1,95 GB |
| Synchopate MaxQ-4bit | ~2,9 mil millones (MoE) | no disponible | GGUF | no disponible | 1,91 GB; KL 0,0102 frente a 0,0067 de este archivo |
| Xylolabs Q4_K_M | ~2,9 mil millones (MoE) | no disponible | GGUF | no disponible | 1,95 GB; KL 0,0278, peor en todas las categorias |
| baidu/Unlimited-SVG (BF16) | ~2,9 mil millones (MoE) | no disponible | safetensors | MIT | Modelo original; referencia de calidad |

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al modelo BF16 original: la KL media es 0,0067, con mayor perdida en graficos (0,021) que en fotos (0,005).
- En diagramas tecnicos pueden aparecer marcas sueltas en los bordes, y en graficos puede colarse alguna palabra extra bajo el titulo, segun la model card.
- En generacion autonoma, algunos SVG pueden quedar incompletos o entrar en bucles, especialmente en graficos y fotografias complejas; en las pruebas, 10 de 55 SVGs no fueron validos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion en la interpretacion de la imagen: el modelo puede inventar elementos no presentes en la entrada.
- La licencia MIT permite uso comercial, pero el modelo base es de Baidu y se desconoce si existen restricciones adicionales no reflejadas en la model card.
- El proyector de vision requiere una unica vista de 2048 x 2048, lo que limita la resolucion de entrada y puede afectar a imagenes con detalles finos.
- No se han publicado benchmarks estandar, por lo que la evaluacion se limita a metricas de divergencia y similitud de la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Unlimited-SVG-2GB-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
