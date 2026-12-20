# davolu/modcluster-logo-svg-v1

## Resumen
modcluster-logo-svg-v1 es un modelo de lenguaje pequeno (22,1 MB) entrenado desde cero por el usuario davolu para la aplicacion Logo Studio de modcluster.com. Su proposito es generar marcas vectoriales SVG geometricas a partir de cero y aplicar refinamientos posteriores sobre disenos existentes, como aumentar el grosor para 16 px, redondear esquinas, dividir espacios negativos en diagonal o convertir a monocromo. El modelo esta disenado para ejecutarse completamente offline en el navegador, sin llamadas a APIs en la nube.

Se publica bajo licencia Apache-2.0 y el repositorio incluye un unico fichero de pesos cuantizado a int8 (logo-svg-v1.int8.bin) junto con un tokenizer.json compartido con Logo Studio. El modelo se presenta como un "small language model" especializado en un dominio muy acotado (diseno de logos vectoriales), no como un modelo de proposito general. No se dispone de informacion sobre arquitectura interna, numero de parametros exacto, longitud de contexto ni datos de entrenamiento.

La relevancia actual del modelo radica en su enfoque: inferencia 100% local en navegador con un peso de solo 22 MB, lo que permite generar SVG en dispositivos consumer (portatiles o moviles) sin depender de servicios externos, con implicaciones de privacidad y coste operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como "small language model" entrenado desde cero) |
| Parametros totales | no disponible (peso del fichero int8: 22,1 MB) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero logo-svg-v1.int8.bin) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propietario (logo-svg-v1.int8.bin) + tokenizer.json |

## Arquitectura y entrenamiento
La model card indica que el modelo fue entrenado desde cero ("trained from scratch") especificamente para flujos de trabajo de diseno de logos vectoriales. No se especifica si la arquitectura es un transformer, un modelo recurrente o una variante hibrida, ni se detallan el numero de capas, dimensiones de embedding, cabezas de atencion ni la longitud de contexto.

Tampoco se proporcionan datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, si se uso RLHF, DPO o fine-tuning supervisado). La unica innovacion tecnica destacable que se menciona es la capacidad de ejecutarse completamente offline en el navegador con un peso de 22,1 MB en int8, lo que sugiere un modelo muy compacto optimizado para inferencia en cliente.

## Capacidades
- Generacion de marcas vectoriales SVG geometricas desde cero para cada direccion de diseno planificada.
- Refinamiento de disenos existentes: aumento de grosor para 16 px, redondeo de esquinas, divisiones de espacio negativo en diagonal y conversion a monocromo.
- Ejecucion 100% offline en navegador (portatil o movil) sin llamadas a APIs en la nube.
- Integracion con Logo Studio de modcluster.com y con el SDK modcluster-sdk.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni soporte multilingue.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking).

## Casos de uso
- Generacion de logos en aplicaciones web de diseno: el modelo puede producir marcas SVG geometricas directamente en el navegador del usuario, sin enviar datos a servidores externos, lo que reduce latencia y preserva la privacidad del diseno.
- Refinamiento iterativo de logos en Logo Studio: aplicar ajustes como redondeo de esquinas o conversion a monocromo sobre un SVG existente, permitiendo iteraciones rapidas en cliente.
- Herramientas de branding offline para dispositivos sin conectividad: al ejecutarse en navegador con 22,1 MB de pesos, puede integrarse en aplicaciones PWA o entornos con conectividad limitada.
- Prototipado rapido de direcciones visuales: generar multiples variantes de una marca geometrica para que el disenador seleccione y refine, acelerando la fase de exploracion.
- Integracion via SDK en pipelines de diseno automatizado: el SDK modcluster-sdk permite invocar el modelo desde aplicaciones propias para generar activos SVG en lote.
- Generacion de iconos y marcas para interfaz (UI): el soporte de grosor optimizado para 16 px lo hace adecuado para iconos de barras de navegacion o menus.
- Educacion y demostraciones de IA en navegador: ejemplo de modelo pequeno especializado que se ejecuta en cliente, util para ensenar inferencia local y cuantizacion int8.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el peso del fichero es de 22,1 MB en int8, por lo que la huella de memoria es muy reducida (del orden de decenas de MB, aunque no se especifica el overhead del runtime).
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse en navegador, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamano del fichero (22,1 MB). No se especifican requisitos minimos.
- Opciones de despliegue: inferencia en navegador (offline) segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (generadores de SVG especializados de 22 MB para navegador).

## Limitaciones y advertencias
- Dominio muy acotado: el modelo esta especializado en generacion y refinamiento de logos SVG geometricos; no es un modelo de proposito general y no se documentan capacidades fuera de ese ambito.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al generar SVG, el riesgo se manifiesta como marcas mal formadas o geometrias invalidas, aunque no se documenta.
- Limitaciones de contexto o idioma: no disponible; no se especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se documentan restricciones adicionales.
- Caveats para produccion: el formato de pesos es un binario propietario (logo-svg-v1.int8.bin) ligado al runtime de Logo Studio y al SDK modcluster-sdk; no se garantiza compatibilidad con runtimes estandar de inferencia. El repositorio tiene 0 descargas y 0 likes, y no se documenta pipeline ni evaluacion independiente.
- La model card no detalla arquitectura, datos de entrenamiento ni evaluacion, lo que limita la reproducibilidad y la confianza en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/davolu/modcluster-logo-svg-v1
- Logo Studio: https://modcluster.com
- SDK: https://github.com/davolu/modcluster-sdk
