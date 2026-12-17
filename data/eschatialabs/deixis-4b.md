# eschatialabs/Deixis-4B

## Resumen

Deixis-4B es un modelo de visión-lenguaje de 4.539 millones de parámetros desarrollado por Eschatia Labs, especializado en "GUI grounding": dado un captura de pantalla y una instrucción en lenguaje natural, devuelve la coordenada de un clic, una caja delimitadora, una acción de arrastre o una negativa explícita cuando el objetivo no está en pantalla. Está construido como un ajuste fino de Hcompany/Holo-3.1-4B y se publica bajo licencia Apache-2.0, con pesos, receta de entrenamiento y benchmark propios.

El modelo resuelve un problema concreto de los agentes de ordenador: traducir instrucciones de alto nivel ("pulsa el icono de Tests", "arrastra model_base.py encima de .gitignore") a coordenadas sobre la interfaz, algo que los árboles de accesibilidad no siempre exponen. Su relevancia actual radica en que es un modelo pequeño (4B) que cabe en una GPU de consumo, soporta seis idiomas (inglés, turco, alemán, japonés, coreano y chino) y compite en cajas y arrastres con modelos de hasta 32B según las cifras declaradas por el autor.

La respuesta se emite siempre como un objeto JSON sobre una rejilla normalizada de 0 a 1.000, lo que simplifica su integración en pipelines de automatización. Existe también una variante Deixis-0.8B pensada para ejecutarse en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (etiqueta `qwen3_5`; modelo base Hcompany/Holo-3.1-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; distribuciones en Ollama, LM Studio y Docker Hub) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Deixis-4B es un ajuste fino del modelo de visión-lenguaje Hcompany/Holo-3.1-4B, con arquitectura de transformer multimodal (etiquetado como `qwen3_5` en el Hub) y pipeline `image-text-to-text`. El modelo recibe una captura de pantalla más una instrucción textual y genera una respuesta estructurada en JSON sobre una rejilla de 0 a 1.000, con cuatro formas posibles: clic (`{"x": ..., "y": ...}`), caja (`{"box": [...]}`), arrastre (`{"start": {...}, "end": {...}}`) y negativa (`{"not_found": true}`).

El entrenamiento se realizó sobre capturas de pantalla en inglés, turco y alemán, según la model card. Las mejoras frente al modelo base son notables en las métricas declaradas: la tasa de negativa ante objetivos ausentes sube del 6,7% al 70,6%, la precisión de caja (IoU50) pasa del 13,7% al 46,0%, la precisión de arrastre del 12,7% al 37,0% y la precisión de clic del 49,3% al 55,3%. Las ganancias en japonés, coreano y chino (entre 3,5 y 10,1 puntos de precisión de clic) se atribuyen a transferencia, ya que esos idiomas no estaban en los datos de entrenamiento. No se dispone de detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- GUI grounding: devuelve coordenadas de clic, cajas delimitadoras y acciones de arrastre sobre capturas de pantalla.
- Detección de objetivos ausentes: emite `{"not_found": true}` cuando el elemento solicitado no está en la pantalla, con una tasa de falsos rechazos del 5,1% según el benchmark del autor.
- Cuatro formas de respuesta en JSON sobre rejilla normalizada 0-1.000, directamente parseables por código.
- Soporte multilingüe en seis idiomas: inglés, turco, alemán, japonés, coreano y chino.
- Capacidad de agente de interfaz: integrable en bucles de automatización de escritorio, navegador y RPA.
- Orientado a modelos pequeños y despliegue en el borde (edge) o en dispositivo.
- No se documenta soporte de tool calling, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Automatización de escritorio y RPA: el modelo localiza controles por descripción textual cuando el árbol de accesibilidad no expone el elemento, y devuelve la coordenada para que el script de automatización ejecute el clic.
- Agentes de navegador: integrado en un bucle de agente web, traduce instrucciones como "pulsa el botón de enviar" a coordenadas sobre la captura, con negativa explícita si el control no está visible.
- Pruebas de interfaz (UI testing): genera clics y arrastres sobre aplicaciones bajo prueba a partir de descripciones en lenguaje natural, útil para suites de pruebas end-to-end que no dependen de selectores.
- Accesibilidad: permite a usuarios con dificultades motoras señalar elementos de la pantalla mediante instrucciones en lenguaje natural, con soporte en seis idiomas.
- Asistente de automatización local: la variante de 4B cabe en una GPU de consumo y la de 0,8B está pensada para el navegador, lo que habilita asistentes de escritorio totalmente locales sin enviar capturas a la nube.
- Automatización de hojas de cálculo y editores: el modelo puede señalar celdas, valores o entradas concretas (por ejemplo, "dibuja una caja alrededor del valor solicitado") y arrastrar archivos entre ubicaciones.
- Integración en pipelines de agentes de ordenador: el proyecto localdive lo usa como componente de percepción cuando el árbol de accesibilidad no basta, ejecutándose íntegramente en la máquina del usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (DeixisBench test v2, split test; métricas no verificadas):

| Metrica | Valor |
|---|---|
| Click accuracy (refusal prompt) | 55,3 |
| Box IoU50 | 46,0 |
| Drag accuracy | 37,0 |
| Absent targets refused | 70,6 |
| Present targets refused (false-refusal-rate, menor es mejor) | 5,1 |

Según la model card, en un subconjunto compartido de DeixisBench el modelo alcanza 46,2% de box IoU50 y 37,0% de precisión de arrastre, los valores más altos de nueve modelos comparados, frente a modelos de hasta 32B. También se indica que Qwen3-VL-4B rechaza el 73,9% de objetivos ausentes con un 34,2% de falsos rechazos, mientras que dos modelos UI-Venus-1.5 superan a Deixis en precisión de clic.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4.539 millones de parámetros, la inferencia en fp16 requiere aproximadamente 9-10 GB de VRAM solo para pesos, y en cuantizaciones de 8 o 4 bits bajaría a rangos de 5-7 GB y 3-4 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible; la model card indica que el modelo es lo bastante pequeño para ejecutarse en una GPU de consumo.
- Cabe en GPU de consumo: sí, según la model card; la variante Deixis-0.8B está diseñada para ejecutarse en el navegador.
- Opciones de despliegue: transformers (librería declarada), Ollama, LM Studio, Docker Hub y ModelScope; también se menciona su uso en localdive.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-4B | 4,54B | no disponible | Box IoU50 46,0; drag 37,0; clic 55,3; rechazo de ausentes 70,6 con 5,1 de falsos rechazos | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Qwen3-VL-4B | no disponible en la informacion | no disponible | Rechazo de ausentes 73,9 con 34,2 de falsos rechazos | no disponible en la informacion | no disponible en la informacion |
| UI-Venus-1.5 (dos variantes) | no disponible en la informacion | no disponible | Mayor precision de clic que Deixis-4B segun la model card | no disponible en la informacion | no disponible en la informacion |
| Deixis-0.8B | 0,8B (segun nombre) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La model card afirma que Deixis-4B obtiene los mejores resultados de caja y arrastre de nueve modelos comparados, incluidos modelos de hasta 32B, aunque dos variantes de UI-Venus-1.5 superan su precisión de clic.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo puede devolver coordenadas para objetivos inexistentes; la tasa de falsos rechazos (5,1%) y la de rechazo correcto (70,6%) indican que aproximadamente un 29% de objetivos ausentes no se rechazan.
- Limitaciones de idioma: el entrenamiento solo usó capturas en inglés, turco y alemán; las capacidades en japonés, coreano y chino provienen de transferencia y no de datos de entrenamiento directos.
- Restricciones de licencia: Apache-2.0 para los pesos y el código; el benchmark DeixisBench se publica bajo CC BY 4.0.
- Caveats para producción: las métricas del model-index están marcadas como no verificadas y proceden del propio autor; la precisión de clic (55,3%) y de arrastre (37,0%) implican que un agente real necesitará verificación posterior de la acción y mecanismos de reintento. No se documentan la longitud de contexto ni los tipos de cuantización soportados.
- El tamaño del repositorio (18,2 GB) sugiere pesos en precisión alta; el despliegue en el borde requerirá cuantización adicional no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio del proyecto: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- GitHub: https://github.com/EschatiaLabs/Deixis
- localdive (proyecto que usa el modelo): https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Ollama: https://ollama.com/mertkayacs/deixis-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-4B
- Variante pequeña: https://huggingface.co/eschatialabs/Deixis-0.8B
