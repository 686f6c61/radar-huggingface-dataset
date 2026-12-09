# anthfu/Qwen3.6-35B-A3B-APEX-GGUF

## Resumen

El repositorio `anthfu/Qwen3.6-35B-A3B-APEX-GGUF` es una publicacion en Hugging Face que, segun su propia model card, no contiene un modelo funcional. El autor indica explicitamente que el repositorio y el espacio de nombres estan "reservados por CyberIncidents" para el seguimiento e investigacion de incidentes de ciberseguridad en Hugging Face, y que previamente fueron utilizados por un actor malicioso. Se trata, por tanto, de una pagina de cuarentena o marcaje, no de una distribucion legitima de pesos.

El nombre del repositorio sugiere una supuesta variante del modelo Qwen3 con arquitectura MoE (mezcla de expertos), 35 mil millones de parametros totales y 3 mil millones de parametros activos, empaquetada en formato GGUF y etiquetada como "APEX". Sin embargo, no hay informacion verificable sobre la existencia real de esos pesos, su procedencia ni su contenido. Los metadatos de Hugging Face muestran cero descargas y cero "likes", y la model card no aporta especificaciones tecnicas.

Por todo ello, esta ficha debe leerse como una advertencia: no se recomienda descargar, cargar ni ejecutar artefactos de este repositorio. Cualquier fichero GGUF presente en un espacio marcado por un equipo de respuesta a incidentes debe considerarse no fiable hasta que se realice un analisis forense independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere `qwen3_moe`, sin confirmar) |
| Parametros totales | no disponible (el nombre sugiere 35B, sin confirmar) |
| Parametros activos | no disponible (el nombre sugiere 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF segun el nombre del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (segun el sufijo del nombre del repositorio) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO). El tag `qwen3_moe` de Hugging Face y el sufijo `A3B` del nombre apuntan a una supuesta arquitectura transformer con mezcla de expertos de tipo disperso, con 3 mil millones de parametros activos por token, pero se trata de inferencias a partir del nombre y no de datos confirmados por el autor.

La model card no documenta ningun proceso de entrenamiento ni publica artefactos verificables (configuracion, tokenizador, pesos originales en safetensors). El unico contenido real de la pagina es un aviso de reserva por parte de CyberIncidents, lo que impide cualquier evaluacion tecnica del supuesto modelo.

## Capacidades

- No se puede confirmar ninguna capacidad del modelo: no hay pesos verificados ni documentacion tecnica.
- No hay evidencia de soporte de generacion de texto, razonamiento, codigo, matematicas o vision.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre modos especiales (thinking mode, vision, audio).

## Casos de uso

- Ninguno recomendado. El repositorio esta marcado como reservado por un equipo de respuesta a incidentes y no debe utilizarse en produccion ni en entornos de desarrollo.
- Analisis forense de artefactos: un equipo de seguridad podria inspeccionar los ficheros en un sandbox aislado para determinar si contienen cargas maliciosas, pero nunca en un entorno conectado a datos reales.
- Documentacion de incidentes: el repositorio puede servir como referencia para estudiar patrones de publicacion abusiva en Hugging Face (suplantacion de nombres de modelos populares, etiquetado falso de arquitecturas).
- Formacion en seguridad de la cadena de suministro de modelos: util como caso de ejemplo de por que conviene verificar autor, licencia y procedencia antes de descargar pesos GGUF de terceros.
- No es adecuado para atencion al cliente, generacion de codigo, analisis de documentos, agentes autonomos ni ninguna otra aplicacion practica.
- No es adecuado como sustituto de Qwen3 u otros modelos MoE legitimos; para esos fines debe acudirse a los repositorios oficiales del desarrollador original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos verificados.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no aplicables; no debe desplegarse.
- Latencia y throughput estimados: no disponibles.

Como referencia puramente orientativa, un modelo MoE de 35B totales y 3B activos en formato GGUF requeriria del orden de 20-24 GB de VRAM en cuantizacion Q4_K_M si existiera y fuera legitimo, pero este dato no procede de la informacion proporcionada y no debe usarse para planificar despliegues de este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anthfu/Qwen3.6-35B-A3B-APEX-GGUF | no disponible (nombre sugiere 35B totales / 3B activos) | no disponible | no disponible | repositorio reservado por CyberIncidents |
| Qwen3-30B-A3B (oficial) | 30B totales / 3B activos | no disponible en esta ficha | no disponible en esta ficha | repositorio oficial de Qwen |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables para establecer una comparativa de rendimiento con este repositorio. Para comparaciones reales debe consultarse la documentacion oficial de los modelos Qwen3 y de sus variantes cuantizadas publicadas por autores reconocidos.

## Limitaciones y advertencias

- El repositorio esta marcado como reservado por CyberIncidents por haber sido utilizado previamente por un actor malicioso; existe riesgo de que los ficheros contengan cargas maliciosas o pesos manipulados.
- No hay licencia declarada, por lo que no existe autorizacion de uso comercial ni de redistribucion.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto e idioma porque no hay modelo verificable.
- Los metadatos (cero descargas, cero "likes", creacion y actualizacion en pocos minutos) son compatibles con una publicacion automatizada o de bajo esfuerzo, no con un lanzamiento de modelo real.
- El nombre imita convenciones de modelos populares (Qwen3, MoE con sufijo A3B, cuantizacion GGUF), lo que puede inducir a error a usuarios que busquen variantes cuantizadas legitimas.
- En produccion, cualquier dependencia de este repositorio debe bloquearse en los controles de cadena de suministro y sustituirse por artefactos de fuentes oficiales verificadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anthfu/Qwen3.6-35B-A3B-APEX-GGUF
- Organizacion que reserva el repositorio: https://huggingface.co/CyberIncidents
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
