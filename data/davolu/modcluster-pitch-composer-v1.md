# davolu/modcluster-pitch-composer-v1

## Resumen

ModCluster Pitch Composer v1 es un modelo de lenguaje pequeno (22,3 MB) entrenado desde cero por el autor davolu para la aplicacion ModCluster Pitch Deck Studio. Su proposito es componer diapositivas estructuradas en formato panoramico para presentaciones de inversores, cubriendo 16 disenos distintos: graficos de barras, graficos de area, anillos de mercado TAM/SAM/SOM, matrices 2x2, tablas comparativas, cronogramas de hoja de ruta, niveles de precios, citas y cuadriculas de equipo.

El modelo se distribuye bajo licencia Apache-2.0 y esta disenado para ejecutarse de forma completamente offline en el navegador, sin llamadas a API en la nube ni limites mensuales. Esta orientacion a la inferencia local en dispositivo (laptop o movil) lo diferencia de los modelos generativos generalistas, ya que prioriza un tamano minimo y una tarea muy acotada (generacion de layouts y graficos para slides) frente a la generacion de texto abierta.

Por su naturaleza especializada, no es un modelo de proposito general: no se han publicado datos sobre arquitectura interna, parametros, contexto, idiomas ni benchmarks. La informacion disponible se limita a la model card y a los enlaces del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (pesos de 22,3 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bin` (pitch-composer-v1.bin) y `tokenizer.json` |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero especificamente para presentaciones de inversores y presentaciones estructuradas. No se especifica la arquitectura (transformer, MoE, SSM u otra), el numero de parametros, el volumen de tokens de entrenamiento ni si se emplearon tecnicas de ajuste como RLHF o DPO.

El unico dato tecnico concreto es el tamano de los pesos (22,3 MB) y la existencia de un fichero `tokenizer.json` compartido con Pitch Deck Studio, lo que sugiere un vocabulario propio orientado a la generacion de estructuras de diapositivas. No hay informacion publicada sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Composicion de diapositivas panoramicas estructuradas en 16 layouts distintos.
- Generacion de graficos de barras y graficos de area.
- Generacion de anillos de mercado TAM/SAM/SOM.
- Generacion de matrices 2x2 y tablas comparativas.
- Generacion de cronogramas de hoja de ruta, niveles de precios, citas y cuadriculas de equipo.
- Ejecucion 100% offline en navegador (laptop o movil) sin llamadas a API en la nube.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta modo de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Generacion de diapositivas de pitch para inversores: el modelo compone directamente layouts estructurados (graficos, matrices, tablas) a partir de la informacion del usuario, reduciendo el trabajo manual de diseno en presentaciones de levantamiento de capital.
- Edicion offline en dispositivo: al ejecutarse en el navegador sin conexion, permite crear y modificar presentaciones en entornos sin acceso a internet o con requisitos de privacidad estrictos.
- Creacion de anillos TAM/SAM/SOM: el modelo genera automaticamente la representacion visual del tamano de mercado direccionable, total y obtenible, un elemento recurrente en pitch decks de startups.
- Matrices 2x2 de posicionamiento competitivo: util para comparar productos o competidores en dos ejes, generando la estructura visual sin herramientas de diseno externas.
- Cronogramas de hoja de ruta: permite construir timelines de producto o hitos de financiacion de forma estructurada y consistente con el resto de la presentacion.
- Tablas comparativas de precios y planes: genera tablas de niveles de precios y comparativas de caracteristicas para propuestas comerciales o presentaciones de producto.
- Integracion en el SDK open source de ModCluster: los desarrolladores pueden incorporar el modelo en sus propias aplicaciones mediante el SDK disponible en GitHub, sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos ocupan 22,3 MB, por lo que el modelo es compatible con ejecucion en CPU y en navegador.
- GPU recomendadas: no se especifican; el diseno apunta a inferencia en dispositivo (laptop o movil) sin GPU dedicada.
- Compatibilidad con GPU de consumo: si, dado el tamano reducido de los pesos, aunque no hay datos oficiales de rendimiento.
- Opciones de despliegue: ejecucion en navegador a traves de ModCluster Pitch Deck Studio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos especializados en composicion de diapositivas o layouts) en la informacion proporcionada. Se trata de un modelo de nicho entrenado desde cero para una aplicacion concreta, por lo que no hay alternativas directas documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado; al ser un modelo especializado en layouts, el riesgo principal seria la generacion de estructuras incorrectas o incoherentes con los datos de entrada.
- Limitaciones de contexto o idioma: no se documentan; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveats para produccion: no hay benchmarks, evaluaciones ni documentacion tecnica sobre arquitectura, contexto o robustez; el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion por la comunidad. El repositorio ocupa 0,0 GB segun la plataforma, aunque la model card menciona un fichero de 22,3 MB. Se recomienda validar su comportamiento antes de integrarlo en flujos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-pitch-composer-v1
- Aplicacion Pitch Deck Studio: https://modcluster.com/dashboard/pitch-deck-studio
- Sitio de ModCluster: https://modcluster.com
- SDK open source: https://github.com/davolu/modcluster-sdk
