# mrinaltbi/tbi-indian-miniature-flux2-klein-4b-lora

## Resumen

TBI Indian Miniature es un adaptador LoRA de estilo para el modelo de difusion FLUX.2 [klein] 4B Base, desarrollado por The Brihaspati Infotech (mrinaltbi en Hugging Face). Su funcion es transferir el estilo de la pintura en miniatura india clasica —la producida en los talleres reales de la India entre aproximadamente 1560 y 1830— a cualquier escena descrita mediante prompt de texto, incluyendo temas contemporaneos como ingenieros de software, partidos de cricket o astronautas.

El adaptador pesa 48 MB y se entrena sobre un modelo base de 4.000 millones de parametros, lo que lo hace ligero y desplegable en hardware de consumo. Se entreno exclusivamente con imagenes de museo de dominio publico (CC0) y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El entrenamiento completo requirio 25 minutos en una unica GPU de 16 GB.

La relevancia del modelo radica en su especializacion: captura rasgos estilisticos dificiles de obtener con prompting generico, como la perspectiva plana, los campos de color mate, el trabajo de linea fina, los textiles estampados y los bordes pintados caracteristicos de la miniatura india. Segun las metricas declaradas por el autor, la similitud estilistica con pinturas reales sube de 0,614 a 0,790 sin degradar la fidelidad al prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion transformer FLUX.2 [klein] 4B Base |
| Parametros totales | 4.000 millones (modelo base); adaptador de 48 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en precision de entrenamiento; el modelo base admite cuantizaciones habituales de diffusers) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA compatible con diffusers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre FLUX.2 [klein] 4B Base, un modelo de difusion de tipo transformer con 4.000 millones de parametros. El LoRA inyecta matrices de bajo rango en las capas del modelo base para especializar la generacion hacia un estilo concreto sin reentrenar los pesos originales, lo que explica su tamano reducido (48 MB) y su bajo coste de entrenamiento.

El entrenamiento se realizo en 25 minutos sobre una unica GPU de 16 GB, a una resolucion de 512 px, y el adaptador funciona correctamente a 1.024 px y en formato retrato. El conjunto de datos esta compuesto exclusivamente por imagenes de museo de dominio publico (CC0) de pinturas de corte indias datadas entre aproximadamente 1560 y 1830. La model card no detalla el numero de imagenes, el numero de pasos ni la composicion exacta del dataset, ni menciona el uso de RLHF o DPO (no aplicable en un modelo de difusion de este tipo). La innovacion principal es la curacion del dataset: datos de patrimonio cultural de dominio publico que permiten una licencia permisiva.

## Capacidades

- Generacion de imagenes text-to-image en estilo de miniatura india clasica, activada mediante la frase de activacion `tbi_miniature style Indian miniature painting`.
- Transferencia de estilo a temas contemporaneos (tecnologia, deporte, escenas urbanas) manteniendo los rasgos formales de la miniatura historica.
- Reproduccion de rasgos estilisticos concretos: perspectiva plana, color mate, linea fina, textiles estampados y bordes pintados.
- Generacion en formato retrato y a resoluciones de hasta 1.024 px, aunque el entrenamiento se hizo a 512 px.
- Soporte de escenas complejas con multiples sujetos (mercados concurridos, escenas mitologicas con animales y arquitectura).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagen.
- Capacidades multilingues de prompt: no disponibles en la informacion proporcionada.

## Casos de uso

- Ilustracion editorial y de prensa: generar imagenes de portada o interiores con estetica de miniatura india para articulos sobre cultura, historia o sociedad, aprovechando que el adaptador aplica el estilo a temas de actualidad como mercados o partidos de cricket.
- Diseno de producto y merchandising: crear estampados, postales, calendarios o laminas decorativas con motivos de patrimonio cultural indio bajo licencia Apache-2.0, sin las restricciones de uso comercial de datasets con copyright.
- Educacion y divulgacion del patrimonio: producir material visual para museos, aulas o exposiciones que explique la pintura de corte india mediante ejemplos generados en su estilo, partiendo de datos de dominio publico.
- Prototipado rapido en estudios de diseno: iterar conceptos visuales con un adaptador de 48 MB que se puede cargar junto al modelo base en una GPU de 16 GB, sin necesidad de infraestructura dedicada.
- Creacion de contenido para redes y campanas: generar imagenes llamativas que fusionan tradicion e iconografia moderna (astronautas, tecnologia) para marcas que quieran un lenguaje visual diferenciado.
- Investigacion en transferencia de estilo: servir como caso de estudio reproducible de LoRA sobre un modelo de difusion de 4B, con metricas declaradas de similitud estilistica y fidelidad al prompt, para experimentos academicos sobre personalizacion de modelos generativos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Modelo base | Con LoRA TBI | Pinturas reales (referencia) |
|---|---|---|---|
| Similitud estilistica (CLIP ViT-L/14, coseno) | 0,614 | 0,790 | 0,874 |
| Fidelidad al prompt (CLIP score, ViT-L/14) | 30,35 | 30,74 | no disponible |

El conjunto de evaluacion es "TBI miniature style test", compuesto por 12 prompts con 2 semillas cada uno (24 imagenes por configuracion). Segun el autor, la imagen generada con el LoRA fue mas cercana al estilo real en las 24 comparaciones lado a lado. La mejora estilistica cierra aproximadamente dos tercios de la brecha respecto a las pinturas reales, mientras que la fidelidad al prompt se mantiene practicamente estable.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B requiere aproximadamente 8-10 GB en precision de entrenamiento (fp16/bf16) y alrededor de 6-8 GB con cuantizacion de 8 bits; el adaptador anade solo 48 MB.
- El entrenamiento del adaptador se realizo en una unica GPU de 16 GB, lo que indica que la inferencia cabe holgadamente en ese rango.
- GPU de consumo compatibles: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y, con cuantizacion, tarjetas de 12 GB como la RTX 3060 o la RTX 4070.
- GPU de datacenter: A100, H100 y L40S para despliegues de alta concurrencia.
- Opciones de despliegue: diffusers (libreria oficial del adaptador), con soporte de carga del LoRA sobre el modelo base; el modelo base puede servirse con los runners habituales de diffusers. No se especifican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion de imagen en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TBI Indian Miniature (este modelo) | 4B + LoRA 48 MB | LoRA de estilo sobre FLUX.2 [klein] | 512 px entrenamiento, 1.024 px inferencia | Apache-2.0 | Hugging Face + demo en Spaces |
| FLUX.2 [klein] 4B Base | 4B | Modelo de difusion base | no disponible | no disponible en la informacion | Hugging Face |
| LoRA de estilo genericos sobre FLUX | variable | LoRA de estilo | variable | variable | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de estilo de miniatura india en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas no esta disponible.

## Limitaciones y advertencias

- Las metricas de estilo y fidelidad al prompt estan declaradas por el autor y no han sido verificadas de forma independiente; deben interpretarse con cautela.
- El conjunto de evaluacion es pequeno (12 prompts x 2 semillas), lo que limita la solidez estadistica de los resultados.
- El entrenamiento se realizo a 512 px; aunque el autor indica que funciona a 1.024 px, pueden aparecer artefactos o perdida de detalle en resoluciones superiores.
- La frase de activacion `tbi_miniature style Indian miniature painting` es necesaria para obtener el estilo; sin ella el comportamiento del adaptador no esta documentado.
- No se documentan sesgos conocidos del adaptador ni del modelo base; al entrenarse con pinturas de corte de un periodo historico concreto, puede reproducir las convenciones sociales y representaciones de esa epoca.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir detalles incoherentes (anatomias incorrectas, texto ilegible, arquitecturas imposibles) en escenas complejas.
- No se especifican los idiomas soportados para los prompts; los ejemplos estan en ingles.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que el entrenamiento se hizo solo con imagenes CC0; conviene verificar la procedencia del modelo base FLUX.2 [klein] 4B para produccion.
- No hay informacion sobre latencia, throughput ni requisitos de VRAM verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrinaltbi/tbi-indian-miniature-flux2-klein-4b-lora
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Tbi-development/tbi-indian-miniature
- Modelo base FLUX.2 [klein] 4B Base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Web de The Brihaspati Infotech: https://www.brihaspatitech.com/
