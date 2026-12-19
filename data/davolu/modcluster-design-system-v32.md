# davolu/modcluster-design-system-v32

## Resumen

ModCluster Design System v3.2 (`design-gen-v32`) es un modelo de lenguaje especializado de muy pequeno tamano (19,1 MB de pesos cuantizados) desarrollado por davolu y entrenado desde cero para transformar una descripcion en lenguaje natural de un sitio web en un sistema de diseno completo: paleta de color, jerarquia de superficies, emparejamiento tipografico, radios y direccion visual. El modelo esta disenado para ejecutarse integramente en el navegador, sin llamadas a servidor, lo que lo hace adecuado para entornos con requisitos estrictos de privacidad y para dispositivos de gama baja.

Su relevancia radica en el enfoque: en lugar de un modelo generalista de gran escala, se trata de un especialista compacto cuyo objetivo es emitir JSON valido con paletas que cumplan WCAG AA por defecto. La model card reporta una evaluacion en vivo sobre 12 prompts abiertos no vistos, con un 12/12 de JSON valido, 12/12 de contraste WCAG AA y 10/10 de aciertos en las senales explicitas del prompt. El modelo forma parte del ecosistema ModCluster Website Studio y se distribuye bajo licencia Apache-2.0.

No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `design-gen-v32.int8.bin`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propio (`.int8.bin`) y `tokenizer.json` |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero ("trained from scratch") de forma exclusiva para la generacion de sistemas de diseno, con un fichero de pesos cuantizado en int8 de 19,1 MB. No se detalla la arquitectura interna (transformer, MoE, SSM u otra), ni el numero de parametros, ni el volumen o composicion de los datos de entrenamiento, ni si se emplearon tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacada por el autor es la ejecucion 100 % offline en navegador, junto con el cumplimiento por defecto de contraste WCAG AA en las combinaciones de fondo, superficie y boton de acento generadas. El modelo respeta senales explicitas del prompt (color, luminosidad, tipografia, estado de animo) y aplica valores por defecto cuando el prompt es breve. No hay informacion sobre tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de sistemas de diseno en formato JSON a partir de prompts en lenguaje natural.
- Produccion de paletas de color con contraste WCAG AA garantizado en las combinaciones evaluadas (fondo, superficie, boton de acento).
- Seleccion de emparejamientos tipograficos (por ejemplo, Space Grotesk + Manrope, Playfair Display + Plus Jakarta Sans, Anton + DM Sans).
- Generacion de jerarquia de superficies, radios y direccion visual.
- Respuesta a senales explicitas del prompt: color, luminosidad, tipografia y tono ("blackish and modern", "pure white with emerald buttons", "acid lime and black").
- Inferencia 100 % offline en navegador, sin llamadas a servidor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de sistemas de diseno en herramientas de creacion web: el modelo recibe el prompt del usuario en un editor tipo Website Studio y devuelve el JSON con paleta, tipografia y superficies, eliminando la necesidad de un backend para esta tarea.
- Aplicaciones de diseno con requisitos de privacidad: al ejecutarse integramente en el navegador, los prompts del usuario no salen del dispositivo, lo que resulta adecuado para entornos sanitarios, legales o corporativos con politicas estrictas de tratamiento de datos.
- Prototipado rapido en dispositivos de gama baja: con 19,1 MB de pesos en int8, el modelo puede cargarse en moviles y portatiles modestos sin GPU dedicada.
- Herramientas educativas de diseno: el modelo puede mostrar a estudiantes como un prompt en lenguaje natural se traduce en decisiones concretas de paleta, contraste y tipografia, con ejemplos reproducibles y verificables.
- Generacion de temas accesibles por defecto: al garantizar WCAG AA en las combinaciones evaluadas, es util en pipelines que necesitan cumplir requisitos de accesibilidad sin revision manual previa.
- Integracion en SDK de terceros: el SDK `modcluster-sdk` permite incorporar el modelo en flujos de generacion de sitios o en asistentes de diseno dentro de aplicaciones web existentes.

## Benchmarks y rendimiento

La model card reporta una evaluacion en vivo sobre 12 prompts abiertos no vistos, ejecutada en el runtime de navegador con salida cruda del modelo y sin posprocesado:

| Metrica | Resultado |
|---|---|
| JSON valido | 12 / 12 |
| Contraste WCAG AA | 12 / 12 |
| Aciertos en senales del prompt | 10 / 10 |

Ejemplos representativos de la tabla publicada:

| Prompt | Modo | Fondo / Acento | Tipografia | Contraste minimo |
|---|---|---|---|---|
| "educational portal" | light | `#F8FAFE` / `#1440E0` | Space Grotesk + Manrope | 7,4:1 |
| "blackish and modern" (portal educativo) | dark | `#090B0E` / `#F5C766` | Syne + Inter | 12,5:1 |
| "pure white ... emerald buttons" (clinica dental) | light | `#FFFFFF` / `#007A52` | Clash Display + Manrope | 5,4:1 |
| "acid lime and black streetwear" | dark | `#0B1A13` / `#A3F224` | Space Grotesk + Inter | 14,2:1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 19,1 MB en int8, por lo que el modelo cabe en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU dentro del navegador.
- Cabe en GPU de consumo: si, aunque el caso de uso declarado es la inferencia en navegador sobre portatil o movil, sin GPU dedicada.
- Opciones de despliegue: runtime propio en navegador (integrado en ModCluster Website Studio y en `modcluster-sdk`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Se trata de un especialista de muy pequeno tamano orientado a generacion de sistemas de diseno en navegador, categoria para la que no se han aportado alternativas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluado de forma especifica; la evaluacion publicada se limita a validez de JSON, contraste WCAG AA y aciertos en senales del prompt.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni idiomas soportados; los ejemplos publicados estan en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta disponible; la evaluacion publicada es de 12 prompts, una muestra pequena. El formato de pesos es propietario (`.int8.bin`) y no es compatible con runtimes estandar como llama.cpp o vLLM, por lo que la integracion depende del SDK del autor.
- El modelo esta especializado exclusivamente en generacion de sistemas de diseno; no debe emplearse para tareas generales de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-design-system-v32
- Sitio del proyecto: https://modcluster.com
- SDK open source: https://github.com/davolu/modcluster-sdk
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
