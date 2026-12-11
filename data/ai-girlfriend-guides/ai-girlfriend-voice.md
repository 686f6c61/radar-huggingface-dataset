# ai-girlfriend-guides/ai-girlfriend-voice

## Resumen

El repositorio `ai-girlfriend-guides/ai-girlfriend-voice` no contiene un modelo de inteligencia artificial. Se trata de una página de afiliación y comparación de aplicaciones comerciales de "novia virtual" con soporte de voz (DreamGF, DreamCompanion, ourdream.ai y Candy AI), publicada en Hugging Face bajo la etiqueta `guide`. El autor, `ai-girlfriend-guides`, no publica pesos, arquitectura ni artefactos de inferencia: el README es un artículo promocional con enlaces de afiliado y advertencia de contenido para mayores de 18 años.

Por tanto, no existe información técnica sobre parámetros, contexto, cuantización o entrenamiento. Cualquier ficha que atribuya capacidades de modelo a este repositorio sería inventada. Esta ficha documenta lo que el repositorio es realmente y advierte de por qué no debe tratarse como un modelo evaluable.

La relevancia de esta entrada es negativa: ilustra cómo Hugging Face aloja contenido que no es un modelo (guías SEO, páginas de afiliación) y por qué los pipelines de descubrimiento de modelos deben filtrar por formato de pesos y tipo de repositorio antes de considerar un artefacto como candidato a despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (idioma del contenido de la guía) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene código de entrenamiento, configuraciones, tokenizadores ni pesos. El contenido es un documento Markdown con tablas comparativas de planes de suscripción y enlaces de afiliado a servicios externos. No hay dataset, no hay proceso de RLHF/DPO y no hay innovación técnica alguna que documentar.

## Capacidades

- Ninguna capacidad de generación, razonamiento, código o visión: el repositorio no incluye un modelo ejecutable.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- El contenido está redactado únicamente en inglés.
- La única "capacidad" del artefacto es servir como página de marketing con enlaces de afiliado.

## Casos de uso

- Auditoría de contenido en Hugging Face: usar este repositorio como ejemplo de falso positivo en búsquedas por etiqueta `guide` para calibrar filtros de descubrimiento.
- Formación en higiene de datos: mostrar a equipos de MLOps por qué conviene validar la presencia de `config.json`, `tokenizer_config.json` y ficheros `.safetensors` antes de descargar un artefacto.
- Estudio de SEO y afiliación: analizar patrones de repositorios creados para posicionamiento en buscadores dentro de plataformas de modelos.
- Pruebas de moderación de contenido: verificar políticas de contenido para adultos y advertencias 18+ en plataformas abiertas.
- Documentación de riesgos de cadena de suministro: ilustrar cómo un enlace de afiliado puede introducir redirecciones externas en un flujo de descarga automatizado.
- Evaluación de licencias: comprobar que la ausencia de licencia impide cualquier uso comercial o redistribución del contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica, no hay pesos que cargar.
- GPU recomendadas: no aplica.
- No cabe en GPU de consumo porque no es un modelo.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): ninguna aplicable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no es un modelo. Las aplicaciones mencionadas en la guía (DreamGF, DreamCompanion, ourdream.ai, Candy AI) son servicios propietarios de pago, no artefactos descargables, y no publican parámetros, contexto ni licencia.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no puede descargarse, ejecutarse ni evaluarse.
- El README incluye enlaces de afiliado y una divulgación explícita de comisión; el contenido es promocional, no técnico.
- Contenido restringido a mayores de 18 años según el propio autor.
- Sin licencia declarada: no se concede permiso de uso comercial ni de redistribución del contenido.
- Riesgo de phishing o redirección: los enlaces apuntan a dominios de seguimiento externos (`t.vlmai-5.com`, `crakseo.com`), ajenos a Hugging Face.
- Cero descargas y cero "likes" en el momento de la consulta, lo que sugiere un artefacto de posicionamiento y no un recurso de referencia.
- No debe incluirse en catálogos de modelos ni en pipelines de selección automática sin un filtro previo por formato de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ai-girlfriend-guides/ai-girlfriend-voice
- Página de comparación citada por el autor: https://nsfw-ai-chat-bot.pages.dev/
- DreamGF (enlace de afiliado del README): https://t.vlmai-5.com/422296/6523
- DreamCompanion (enlace de afiliado del README): https://t.vlmai-5.com/422296/8275
- ourdream.ai (enlace de afiliado del README): https://t.vlmai-5.com/422296/7709
- Candy AI (enlace de afiliado del README): https://t.vlmai-5.com/422296/6646
