# hikayat-zaman-eg/rihla

## Resumen

Rihla (رحلة) es un repositorio publicado en Hugging Face bajo el identificador `hikayat-zaman-eg/rihla` el 20 de diciembre de 2026. Pese a su alojamiento en una plataforma de modelos, la información disponible indica que no se trata de un modelo de lenguaje: la model card describe una aplicación para Android distribuida como fichero APK (versión 0.4.9), con instrucciones de instalación manual desde Chrome y de actualización sobre versiones anteriores conservando las partidas guardadas.

El repositorio ocupa 0,1 GB y el autor lo ha etiquetado únicamente con `region:us`, sin pipeline declarado, sin licencia especificada y sin idiomas indicados. La model card no contiene ninguna descripción de arquitectura, pesos, tokenizador ni proceso de entrenamiento, por lo que no existe evidencia de que el contenido sea un modelo desplegable con `transformers`, `vLLM` u otra herramienta equivalente.

Para un desarrollador o investigador, este repositorio no es evaluable como modelo de IA: no hay tarjeta técnica, no hay métricas, no hay pesos en formato estándar (safetensors o GGUF) y la única instrucción funcional es instalar un APK. Cualquier decisión técnica sobre él debería limitarse a tratarlo como una aplicación Android empaquetada, no como un artefacto de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe arquitectura de red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card esta redactada en arabe) |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio contiene un fichero APK de Android (`rihla.apk`) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura en la model card. No se menciona si se trata de un transformer, un modelo MoE, una arquitectura híbrida o un sistema basado en SSM, ni hay referencia a capas, dimensión de embeddings, cabezas de atención, tokenizador o vocabulario.

Tampoco se documenta el entrenamiento: no se indica número de tokens, composición del dataset, técnicas de ajuste como RLHF o DPO, ni uso de datos sintéticos. La única información técnica explícita es el formato de distribución (APK para Android), la versión 0.4.9 y el tamaño del repositorio (0,1 GB). Cualquier afirmación sobre metodología de entrenamiento sería especulativa y no debe asumirse.

## Capacidades

- Distribución como aplicación Android instalable mediante APK, con descarga sin cuenta.
- Actualización sobre versiones previas conservando los datos guardados de la partida, según las instrucciones de la model card.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión o audio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; la model card está en árabe y no se enumeran idiomas del producto.
- No se documentan modos especiales (etiquetas think, visión, audio) ni tiempos de respuesta.

## Casos de uso

- Distribución de una aplicación Android de forma directa: el repositorio sirve como punto de descarga de un APK alojado en Hugging Face, sin pasar por Google Play, para usuarios que instalan manualmente desde Chrome.
- Pruebas de instalación y actualización: el texto de la model card describe el flujo de actualización sobre una versión antigua conservando las partidas guardadas, útil para validar procesos de migración de datos en aplicaciones móviles.
- Archivado de versiones: el repositorio mantiene un artefacto con versión explícita (0.4.9) y fecha de actualización, lo que permite trazabilidad de builds a lo largo del tiempo.
- Evaluación de riesgos de sideloading: un equipo de seguridad puede usar el repositorio como caso de estudio para analizar los permisos que solicita un APK distribuido fuera de tienda oficial.
- Integración en pipelines de publicación de artefactos: el enlace directo `resolve/main/rihla.apk` permite automatizar descargas y comprobaciones de integridad en un proceso de distribución interna.
- Documentación multilingüe de producto: la model card en árabe sirve como referencia para equipos que necesitan redactar guías de instalación orientadas a usuarios de habla árabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos de modelo que cargar en GPU.
- GPU recomendadas: no aplica ni se indica en la información disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Requisitos del artefacto: dispositivo Android con capacidad de instalar APK desde Chrome, con permiso de instalación de aplicaciones de origen desconocido habilitado durante la instalación.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama, TGI ni ningún servidor de inferencia; el único mecanismo descrito es la instalación del APK.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables al tratarse de un artefacto que no se presenta como modelo de lenguaje. No hay datos de parámetros, contexto, rendimiento ni licencia que permitan establecer una comparación técnica.

| Criterio | Rihla (`hikayat-zaman-eg/rihla`) | Alternativas comparables |
|---|---|---|
| Tipo de artefacto | APK de Android | No disponible |
| Parametros | No disponible | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | No disponible | No disponible |
| Rendimiento publicado | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no describe ningún modelo de IA: no hay arquitectura, pesos, métricas ni tokenizador que evaluar. Tratarlo como modelo en un catálogo de IA sería un error.
- No se declara licencia, por lo que no puede asumirse ningún permiso de uso comercial, redistribución ni modificación del artefacto.
- El producto se distribuye fuera de tiendas oficiales (sideloading de un APK), lo que implica riesgos de seguridad y de actualización que deben evaluarse antes de instalar en dispositivos de producción.
- La instalación requiere habilitar permisos de instalación desde el navegador, lo que amplía la superficie de exposición del dispositivo.
- La model card no indica compatibilidad de versiones mínimas de Android ni requisitos de hardware del dispositivo, por lo que la compatibilidad real es desconocida.
- No hay evidencia de mantenimiento continuado: la versión documentada es la 0.4.9 y no se describen canales de soporte, issues ni histórico de cambios.
- No se documenta cómo se gestionan los datos del usuario ni si la aplicación realiza peticiones de red, aspecto crítico en una aplicación que conserva partidas guardadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hikayat-zaman-eg/rihla
- Descarga directa del APK: https://huggingface.co/hikayat-zaman-eg/rihla/resolve/main/rihla.apk
