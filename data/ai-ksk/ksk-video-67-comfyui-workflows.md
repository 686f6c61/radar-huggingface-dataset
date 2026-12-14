# AI-KSK/ksk-video-67-comfyui-workflows

## Resumen

AI-KSK/ksk-video-67-comfyui-workflows no es un modelo de IA, sino un repositorio de documentación publicado en Hugging Face que recoge las notas del episodio 67 de la serie AI-KSK. El episodio documenta una prueba practica del stack AllInOne-Wan 2.2 con VACE integrado, comparado contra Fun-VACE puro, dentro de ComfyUI.

El repositorio no contiene pesos, grafos ejecutables ni código de inferencia: únicamente incluye el README con la ficha del episodio, un fichero `episode.json` con anclas de video y enlaces, y fotogramas estáticos. El autor declara explícitamente que no entrena modelos, no redistribuye pesos de terceros y no reclama autoría sobre los modelos usados.

Su relevancia es limitada para desarrolladores que buscan un modelo desplegable: se trata de material divulgativo y de trazabilidad de experimentos con modelos de video de terceros, no de un artefacto listo para producción. Quien necesite evaluar AllInOne-Wan 2.2 o VACE deberá acudir a las fuentes originales de esos proyectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de documentación, no de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y chino (idiomas de la documentación) |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no define ni entrena ninguna arquitectura. Su contenido se limita a documentación del episodio, un fichero `episode.json` con anclas (video, companion en DEV, serie) y fotogramas estáticos del experimento.

El episodio describe el uso de modelos abiertos de terceros (AllInOne-Wan 2.2 con VACE integrado y Fun-VACE) junto con nodos personalizados de ComfyUI. El autor no aporta datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque no ha entrenado ningún modelo. Tampoco se documenta ninguna innovación técnica propia más allá del registro del flujo de trabajo y de los puntos de fallo encontrados durante la prueba.

## Capacidades

- Registro escrito de un episodio técnico sobre generación de video e imagen en ComfyUI.
- Documentación de la pila empleada: AllInOne-Wan 2.2 con VACE integrado y comparación con Fun-VACE puro.
- Listado de ajustes, puntos de fallo y fotogramas estáticos que sobrevivieron al experimento.
- Fichero `episode.json` con anclas legibles por máquina (video, companion en DEV, serie).
- Enlaces a recursos externos y a la plataforma afiliada 88API.
- No incluye grafo ComfyUI ejecutable, pesos, scripts de inferencia ni API de modelo.
- No ofrece generación de texto, código, visión, audio ni tool calling: no es un modelo.

## Casos de uso

- Reconstrucción de un flujo de video en ComfyUI: el lector puede seguir el walkthrough del episodio y replicar en su propia instancia de ComfyUI los nodos y checkpoints mostrados, usando las notas como guía de referencia y esperando ajustar rutas de modelos y versiones de nodos.
- Diagnóstico de fallos en pipelines de video: los "known issues" documentados (dependencia de hardware y versión, direcciones de video/drive/mirror cambiantes) sirven como lista de comprobación previa antes de invertir tiempo en un montaje propio.
- Evaluación comparativa rápida de stacks: el episodio contrasta AllInOne-Wan 2.2 con VACE integrado frente a Fun-VACE puro, lo que resulta útil para decidir qué combinación probar primero en un proyecto de generación de video.
- Trazabilidad de experimentos: el fichero `episode.json` y el companion en DEV permiten enlazar el video, las notas y la serie desde un cuaderno de laboratorio o un repositorio interno de I+D.
- Formación y divulgación: el material sirve como companion escrito para talleres o sesiones internas sobre ComfyUI y modelos de video abiertos, ya que documenta el brief, la pila y los puntos de ruptura sin presentar un demo idealizado.
- Punto de partida para integraciones con API de terceros: el enlace a 88API permite explorar rutas alternativas de acceso a modelos, aunque se trata de un enlace de afiliado y debe evaluarse con cautela.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica expresamente que no publica ningún benchmark de wall-clock porque el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y que un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no ejecuta inferencia).
- GPU recomendadas: no disponible; el autor señala que los resultados del walkthrough dependen del hardware empleado.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; no hay grafo ni pesos. Para reproducir el episodio se requiere una instalación de ComfyUI con los nodos personalizados mostrados en el walkthrough.
- Latencia y throughput estimados: no disponibles; el autor descarta publicar cifras sin parámetros de contexto.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no existe una comparativa directa con alternativas de la misma categoría. Como referencia del contenido, el episodio menciona dos stacks de terceros que sí son modelos o pipelines de video: AllInOne-Wan 2.2 con VACE integrado y Fun-VACE puro. No se aportan parámetros, contexto, rendimiento ni licencia de esos proyectos en la información disponible.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, grafo ejecutable ni código de inferencia; no puede desplegarse ni evaluarse como tal.
- No se puede ejecutar ni diferenciar contra una instalación local, tal como advierte el propio autor.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de ComfyUI y de los nodos personalizados; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de video, drive y mirror se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- El repositorio incluye un enlace de afiliado a 88API con posible comisión para el autor; debe tratarse como contenido promocional.
- Los modelos y herramientas discutidos son releases de terceros bajo sus propios términos; este repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- No hay datos de sesgos, alucinación ni limitaciones de idioma aplicables, porque no hay modelo subyacente propio.
- La licencia Apache-2.0 cubre únicamente las notas y fotogramas del repositorio, no los modelos de terceros referenciados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-67-comfyui-workflows
- Companion escrito en DEV.to: https://dev.to/ai-ksk/allinone-wan-22-with-vace-merged-in-tested-against-pure-fun-vace-50kl
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
