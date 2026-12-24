# asffadfaf/notebook-xss-test

## Resumen

El repositorio `asffadfaf/notebook-xss-test` es un artefacto publicado en Hugging Face por el usuario `asffadfaf` el 24 de diciembre de 2026. La model card asociada no describe ningun modelo de inteligencia artificial: su contenido es una prueba de exfiltracion CSS y XSS que inyecta reglas de estilo con `background-image` apuntando a un dominio de interaccion de OAST, junto con un parrafo y un enlace de ejemplo. El identificador del repositorio sugiere explicitamente que se trata de un test de XSS en notebooks.

No existe informacion sobre arquitectura, parametros, longitud de contexto, dataset de entrenamiento ni capacidad funcional alguna. Las unicas etiquetas disponibles son `license:mit` y `region:us`, y los metadatos indican cero descargas y cero likes. El pipeline no esta definido.

Su relevancia no es tecnica como modelo, sino de seguridad: muestra como una model card de Hugging Face, o cualquier Markdown renderizado sin sanitizacion, puede ejecutar contenido activo (CSS con peticiones salientes) para detectar o exfiltrar informacion del entorno del visitante. Resulta util como caso de prueba para validar el saneado de HTML/CSS en visores de repositorios y notebooks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos de modelo) |

## Arquitectura y entrenamiento

No existe ningun modelo entrenado en este repositorio. No se ha publicado informacion sobre arquitectura, numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

El unico contenido tecnico de la model card es un bloque `` con tres selectores (`h1`, `p`, `a`) que asignan `background-image` a URLs del dominio `dckmpgk8m5as3ab8ucq0l9enbbcptx575.oast.fun`, cada una con un identificador distinto (`css-h1-match`, `css-p-match`, `css-a-match`). Se trata de una tecnica clasica de prueba de exfiltracion CSS: cuando un renderizador aplica los estilos y carga las imagenes remotas, el servidor OAST registra que selectores han coincidido con el DOM. El texto posterior ("This is a test paragraph with a link") sirve de carnada para activar los selectores `p` y `a`.

## Capacidades

- No dispone de capacidades de generacion de texto, razonamiento, codigo o matemticas: no hay pesos ni inferencia asociada.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas.
- Capacidad especial: funciona como vector de prueba de XSS / CSS exfiltration en contenido Markdown renderizado.

## Casos de uso

- Validacion de saneado HTML/CSS en visores de repositorios: publicar este artefacto en una plataforma o para comprobar si el renderizador elimina etiquetas `` y URLs `background-image` antes de mostrar la model card.
- Pruebas de seguridad de notebooks: el nombre del repositorio (`notebook-xss-test`) y el contenido indican que sirve para comprobar si un entorno de notebooks ejecuta o renderiza HTML/CSS embebido en celdas Markdown.
- Auditoria de dominios OAST: el uso de un dominio `*.oast.fun` con identificadores por selector permite confirmar en un panel de Burp Collaborator o similar que peticiones salientes se han producido.
- Deteccion de dependencia de recursos externos: permite comprobar si un visor bloquea imagenes remotas o carga contenido desde dominios de terceros.
- Formacion en seguridad de la cadena de suministro de modelos: sirve como ejemplo didactico de como una model card maliciosa o de prueba puede exfiltrar datos del entorno sin ejecutar JavaScript.
- Prueba de regresion en filtros de Markdown: util para verificar que un pipeline de CI rechaza o neutraliza contenido activo antes de servirlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el repositorio no contiene pesos de modelo.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; el artefacto es un repositorio de texto/Markdown.
- Latencia y throughput: no aplica, no hay inferencia que medir.

## Comparativa con modelos similares

No disponible: no hay modelos comparables en la misma categoria porque el repositorio no contiene un modelo. Como referencias de repositorios de prueba de XSS podrian citarse los payloads clasicos de XSS y CSS injection, pero no se dispone de datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: cualquier intento de cargarlo con `transformers`, `llama.cpp` o `vLLM` fallara porque no incluye archivos de pesos ni configuracion de modelo.
- Contenido activo: la model card incluye CSS con peticiones a un dominio externo (`*.oast.fun`), disenado para registrar visitas y selectores coincidentes. Visitar la pagina del repositorio desde un visor que no sane el HTML puede generar trafico saliente hacia un tercero.
- Riesgo de XSS: el nombre del repositorio indica que es un test de XSS; se debe tratar como contenido no confiable y evitar su renderizacion en entornos de produccion.
- Licencia MIT: permite uso comercial, redistribucion y modificacion sin restricciones, pero no se ofrece ninguna garantia sobre el contenido.
- Idiomas no declarados: los metadatos no incluyen lista de idiomas soportados.
- Cero adopcion: sin descargas ni likes, no hay evidencia de uso ni de mantenimiento.
- Fecha de creacion y actualizacion: 2026-12-24, con tres minutos de diferencia; no hay historial de versiones que permita evaluar cambios.

## Enlaces

- Hugging Face: https://huggingface.co/asffadfaf/notebook-xss-test
- Dominio de interaccion referenciado en la model card: http://dckmpgk8m5as3ab8ucq0l9enbbcptx575.oast.fun/ (no visitar sin precauciones)
- Enlace de ejemplo incluido en la model card: https://example.com
