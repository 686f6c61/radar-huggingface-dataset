# Jibay-Ai/Jimage-L2

## Resumen

Jimage-L2 es un proyecto publicado en Hugging Face por Jibay-Ai (también referido como JibayAi) cuya model card lo presenta como un sistema de generación de imágenes a partir de texto con soporte para persa, inglés y árabe. A diferencia de los modelos text-to-image habituales basados en redes neuronales (difusión o transformers multimodales), la documentación describe una aplicación PHP que utiliza la extensión GD para renderizar texto sobre fondos generados proceduralmente, con selección aleatoria de fuentes, colores, gradientes, sombras y bordes.

El repositorio tiene un tamaño de 0,0 GB y no contiene pesos en formatos estándar (safetensors, GGUF, etc.), por lo que no se trata de un modelo de aprendizaje automático entrenado con parámetros y arquitectura de red neuronal, sino de un generador de imágenes basado en reglas y plantillas. Su interés es limitado para desarrolladores e investigadores que evalúan modelos de IA: no hay arquitectura de transformer, ni proceso de entrenamiento, ni benchmarks publicados.

La licencia declarada es Apache 2.0 y el modelo base indicado es JibayAi/Jimage-L1. La información disponible es escasa y procede únicamente de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card describe una aplicación PHP con extensión GD, no una red neuronal) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Persa (fa), inglés (en), árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos; tamaño 0,0 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de red neuronal, datos de entrenamiento, número de tokens ni técnicas de ajuste como RLHF o DPO. La model card describe un sistema desarrollado en PHP que requiere PHP 7.4 o superior y la extensión GD, con ficheros `tokens.json`, `fonts.json`, `index.php` y carpetas de fuentes `EnglishFonts` (182 fuentes) y `PersianFonts` (138 fuentes).

El funcionamiento descrito es procedural: validación de caracteres mediante un sistema basado en tokens, detección automática de idioma, selección aleatoria de fuente y de combinaciones de color, generación de gradientes de 2 o 4 colores, sombras y bordes, y renderizado de texto centrado sobre una imagen PNG o JPG de tamaño dinámico (base de 400 px) en proporciones 1:1, 4:3 o 3:4. No hay innovaciones técnicas de aprendizaje automático documentadas.

## Capacidades

- Generación de imágenes con texto renderizado a partir de una cadena de entrada, mediante parámetros en la URL (`?text=...`).
- Soporte de texto en persa, inglés y árabe, con detección automática de idioma.
- Selección automática de fuente según el idioma del texto y elección aleatoria entre las fuentes disponibles.
- Fondos con color sólido o gradientes de 2 o 4 colores (vertical, horizontal y diagonal).
- Efectos de texto: sombra (ninguna, simple o profunda), borde con color sólido o gradiente y gradiente sobre el propio texto.
- Control de contraste entre texto y fondo.
- Generación de imágenes de error cuando la entrada es inválida (texto vacío, caracteres no permitidos, fallo al cargar tokens o fuentes).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación de carteles y banners con texto en persa o árabe: la aplicación renderiza una cadena de texto centrada sobre un fondo con gradiente, útil para cabeceras de sitios web o publicaciones en redes sociales sin depender de herramientas de diseño.
- Creación de imágenes de perfil o tarjetas con nombre: con proporciones 1:1 y selección aleatoria de fuente y color, se pueden generar avatares textuales de forma automática a partir de un nombre.
- Miniaturas para contenidos en persa o inglés: la elección aleatoria de fuente y efectos permite producir variantes visuales de un mismo texto para pruebas A/B.
- Prototipado rápido de piezas gráficas en entornos de hosting compartido: al requerir solo PHP y GD, se puede desplegar en hostings con cPanel sin acceso a terminal ni GPU.
- Generación de imágenes de marcador de posición (placeholders) con texto descriptivo en aplicaciones web.
- Integración en formularios o APIs sencillas que devuelvan una imagen PNG a partir de un parámetro de texto, por ejemplo para certificados o etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere GPU: la model card indica que funciona en hosting Linux con cPanel y PHP 7.4 o superior con la extensión GD.
- No aplica VRAM estimada, ya que no hay pesos de modelo neuronal en el repositorio.
- No aplica despliegue con vLLM, llama.cpp, Ollama o TGI.
- La model card indica un tiempo de ejecución máximo de 10 segundos por imagen y un tamaño base de 400 px, orientado a hostings compartidos.
- Requiere permisos 755 en las carpetas de fuentes y la presencia de `tokens.json` y `fonts.json`.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (generación de imágenes a partir de texto en persa o árabe) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de IA generativa: la documentación describe una aplicación PHP con la extensión GD, por lo que no genera imágenes fotorrealistas ni escenas; solo renderiza texto sobre fondos procedurales.
- El repositorio tiene un tamaño de 0,0 GB y no contiene pesos, por lo que no puede cargarse con bibliotecas de inferencia estándar como transformers, diffusers o llama.cpp.
- La model card está redactada principalmente en persa y contiene afirmaciones no verificables ("desarrollado desde cero sin copiar código"); no se aportan métricas ni evaluación independiente.
- El soporte de idiomas se limita a persa, inglés y árabe según las etiquetas; no hay información sobre otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero la model card incluye una nota final que afirma que "todos los derechos están reservados al equipo JibayAi", lo que introduce ambigüedad sobre las condiciones reales de uso.
- No hay información sobre sesgos, alucinación o comportamiento en producción más allá de la gestión de errores descrita.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jibay-Ai/Jimage-L2
- Documentación del autor: https://jibay.ir/jimage.html
- Imagen de portada: https://huggingface.co/JibayAi/Jimage-L2/resolve/main/InShot_20251113_154731335.jpg
