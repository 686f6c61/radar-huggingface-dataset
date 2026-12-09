# anthfu/supergemma4-26b-uncensored-gguf-v2

## Resumen

supergemma4-26b-uncensored-gguf-v2 es un repositorio alojado en Hugging Face bajo el identificador `anthfu/supergemma4-26b-uncensored-gguf-v2`. Segun la informacion disponible, no se trata de un modelo publicado de forma convencional, sino de un espacio reservado por la organizacion CyberIncidents para el seguimiento e investigacion de incidentes de ciberseguridad en Hugging Face, segun reza la propia model card. El repositorio indica explicitamente que fue utilizado previamente por un actor malicioso ("previously used by a bad actor").

El nombre del repositorio sugiere un modelo derivado de la familia Gemma 3, con 26.000 millones de parametros, en formato GGUF y con un ajuste orientado a eliminar restricciones de alineacion (uncensored). Sin embargo, la model card no contiene informacion tecnica verificable sobre arquitectura, datos de entrenamiento, pesos o procesos de ajuste, y el repositorio aparece marcado como reservado por un tercero.

Por tanto, esta ficha documenta el estado real del repositorio: un artefacto retirado o intervenido por motivos de seguridad, sin especificaciones publicas fiables. Cualquier dato sobre el modelo subyacente debe considerarse no disponible a partir de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Gemma 3, sin confirmar) |
| Parametros totales | no disponible (el nombre sugiere 26B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el nombre indica formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (segun el nombre del repositorio; no verificable) |

## Arquitectura y entrenamiento

No se ha publicado informacion verificable sobre la arquitectura del modelo. El identificador incluye la cadena "gemma4-26b", lo que podria sugerir una base de la familia Gemma 3 de Google con 26.000 millones de parametros, pero la model card no confirma esta correspondencia ni detalla si se trata de un transformer denso, un modelo MoE o una variante hibrida.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de ajuste (SFT, RLHF, DPO) ni el metodo empleado para el ajuste "uncensored". La model card unicamente contiene un aviso de reserva del repositorio por parte de CyberIncidents, sin documentacion tecnica asociada.

## Capacidades

- No disponible. La model card no describe capacidades funcionales del modelo.
- No se confirma soporte de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingue.
- No se confirma ningun modo especial (thinking mode, vision, audio).

## Casos de uso

- No disponible. Al no existir documentacion tecnica verificable ni pesos accesibles de forma fiable, no es posible recomendar casos de uso legitimos.
- El repositorio figura como reservado por CyberIncidents para investigacion de incidentes, por lo que su unico uso documentado es forense o de analisis de seguridad.
- Cualquier integracion en produccion, atencion al cliente, generacion de codigo, analisis de documentos, agentes autonomos o pipelines de datos queda fuera de alcance por falta de especificaciones y por el estado del repositorio.
- No se recomienda su descarga ni despliegue sin una evaluacion de seguridad previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el formato GGUF sugerido seria compatible con llama.cpp u Ollama, pero no se confirma ni se recomienda su uso).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos verificables del modelo como para establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio esta marcado como reservado por CyberIncidents por haber sido utilizado previamente por un actor malicioso; existe riesgo de seguridad asociado a su contenido.
- No hay licencia declarada, por lo que se desconoce si el uso comercial esta permitido.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto o idioma.
- El ajuste "uncensored" sugerido por el nombre implica, en su caso, la eliminacion de barreras de seguridad, con el consiguiente riesgo de generar contenido danino, ilegal o no alineado.
- No debe utilizarse en produccion ni integrarse en sistemas sin una auditoria de seguridad y una verificacion independiente de los pesos.
- La ausencia de pipeline, idiomas y licencia impide cualquier evaluacion de cumplimiento normativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anthfu/supergemma4-26b-uncensored-gguf-v2
- Organizacion que reserva el repositorio: https://huggingface.co/CyberIncidents
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales.
