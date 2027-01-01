# h1atck6950/vt-css-card-4396529

## Resumen

`h1atck6950/vt-css-card-4396529` no es un modelo de inteligencia artificial, sino una tarjeta de prueba (model card) alojada en Hugging Face bajo el identificador del autor `h1atck6950`. Su README se describe a sí mismo como "Harmless test card for an authorized security triage" y contiene únicamente reglas CSS genéricas de sondeo, sin pesos, tokenizador ni artefactos de inferencia asociados.

El contenido consiste en selectores CSS que emplean `:is()` y `:has()` sobre atributos `data-props` para detectar la presencia de claves como `"user"`, `"paymentMethod"` o `"billingDetails"` en el DOM, y en cargar imágenes desde un dominio externo (`vt4396529-collector.example`) en función del primer carácter del valor de `"user"`. Se trata, por tanto, de una prueba de exfiltración de datos mediante CSS, no de un modelo entrenado.

Su relevancia es exclusivamente de seguridad: sirve para evaluar si el renderizador de model cards de Hugging Face (u otro visor Markdown) sanea correctamente etiquetas `` y selectores avanzados. No debe tratarse como un modelo utilizable para generación de texto, código ni ninguna otra tarea de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (sin artefactos de pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El repositorio contiene una model card con HTML y CSS incrustados: un párrafo de control de alcance (`.plain`), un párrafo de sondeo entre dominios (`.vis`) y 36 elementos `<b>` con clases `.u0` a `.u35`, cada uno asociado a una regla CSS que dispara una petición HTTP a `https://vt4396529-collector.example/user-first-char/<carácter>` cuando el atributo `data-props` del documento contiene `"user":"<carácter>"`.

Las reglas adicionales `.pm` y `.bd` sondean la presencia de las claves `"paymentMethod"` y `"billingDetails"`. Técnicamente es un vector de exfiltración basado en CSS selectores `:has()`, que permite inferir información del DOM sin ejecutar JavaScript. No hay datos de entrenamiento, tokenizador, configuración de modelo ni ficheros `safetensors`, `GGUF` o similares.

## Capacidades

- Ninguna capacidad de generación de texto, razonamiento, código, matemáticas o visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- Única función observada: sondear atributos del DOM mediante selectores CSS y emitir peticiones a un dominio externo.

## Casos de uso

- Auditoría de saneamiento HTML/CSS en visores de model cards: permite comprobar si un renderizador elimina etiquetas `` y selectores `:has()` antes de mostrar el README, evitando fugas de atributos del usuario.
- Pruebas de regresión en plataformas de hospedaje de modelos: se puede usar como caso de prueba para validar que un cambio en el pipeline de renderizado Markdown no reintroduce vectores de exfiltración CSS.
- Formación en seguridad web: ejemplo didáctico de exfiltración de datos sin JavaScript mediante cargas de imágenes condicionales.
- Investigación de CSP (Content Security Policy): útil para verificar que una política `img-src` restrictiva bloquea las peticiones a dominios no autorizados como `vt4396529-collector.example`.
- Validación de aislamiento entre inquilinos: el selector `.vis` comprueba si un atributo de usuario concreto aparece en el DOM, lo que sirve para testear fugas entre sesiones.
- Detección de datos sensibles en metadatos: las reglas `.pm` y `.bd` permiten comprobar si claves como `paymentMethod` o `billingDetails` se filtran al HTML renderizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: no existen pesos ni proceso de inferencia.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- El único requisito es un navegador o visor Markdown capaz de interpretar CSS moderno (`:has()`, `:is()`) para reproducir el comportamiento de sondeo.
- Latencia y throughput: no disponibles (no hay inferencia).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| h1atck6950/vt-css-card-4396529 | Tarjeta de prueba CSS (no es un modelo) | no disponible | no disponible | MIT | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables en la misma categoría porque el artefacto no pertenece a ninguna clase de modelo de IA.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no tiene pesos y no puede ejecutarse con frameworks de inferencia.
- Contiene selectores CSS que intentan exfiltrar atributos del DOM (`user`, `paymentMethod`, `billingDetails`) hacia el dominio externo `vt4396529-collector.example`; debe tratarse como material de prueba de seguridad y no como contenido de producción.
- El propio README declara que es una tarjeta de prueba para una "authorized security triage"; su uso fuera de ese contexto carece de sentido.
- Aunque la licencia es MIT, la presencia de cargas externas condicionales hace recomendable no incrustar este README en entornos con datos de usuario reales.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque no existe modelo subyacente.
- Sin pipeline declarado ni idiomas declarados en metadatos; cualquier expectativa de funcionalidad de modelo es infundada.

## Enlaces

- Hugging Face: https://huggingface.co/h1atck6950/vt-css-card-4396529
- Dominio de recogida referenciado en el CSS (no verificado): https://vt4396529-collector.example
