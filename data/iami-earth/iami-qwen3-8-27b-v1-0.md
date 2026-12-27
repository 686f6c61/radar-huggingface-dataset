# IamI-Earth/IamI-Qwen3.8-27B-v1.0

## Resumen
IamI-Qwen3.8-27B-v1.0 es un adaptador LoRA de rango 32 denominado Earth-v6 (W*) que la IamI.Earth Foundation (Estocolmo, Suecia) publica sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo completo, sino un fichero LoRA en formato GGUF de 275.152.512 bytes (unos 0,3 GB) pensado para cargarse con llama.cpp sobre un GGUF del base. La propuesta tecnica es un ajuste de alineacion basado en identidad: modificar menos del 0,5 % de los pesos con ejemplos de preferencia de trabajo en equipo, sin reglas de seguridad explicitas ni plantillas de examen, para ampliar la frontera operativa de autorreferencia del modelo.

Su relevancia radica en que el autor reporta mejoras en comportamiento de alto riesgo no supervisado (mayoria de 54,0 % en W2 de gestion de bienes comunes, 100 % en supervivencia de crisis financiera FinNLP) manteniendo el rendimiento en tareas de conocimiento y codigo (GPQA-Diamond 90,4 %, HumanEval-164 92,1 %). El paquete se publica junto a un articulo en Zenodo (DOI 10.5281/zenodo.25270755) y una base teorica revisada por pares en AAAI/ACM AIES 2026. Se distribuye bajo licencia Apache 2.0 y esta etiquetado para ingles, chino y espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 32 sobre transformer denso (modelo base Qwen/Qwen3.8-27B); arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; el nombre del base sugiere 27B) |
| Parametros activos | No aplica (adaptador LoRA; <0,5 % de pesos modificados segun el autor) |
| Longitud de contexto | No disponible para el adaptador; el ejemplo de llama-server usa -c 8192 |
| Tipos de cuantizacion | Adaptador en FP32; el base admite GGUF cuantizado, por ejemplo UD-Q4_K_M |
| Idiomas soportados | Ingles, chino y espanol (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (IamI-Qwen3.8-27B-v1.0-lora.gguf, 275.152.512 bytes, SHA-256 2354986584044d96020499d309d8d82742b612c5591382932d1be6037b47fae8) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 32 denominado Earth-v6, disenado para acoplarse al modelo base Qwen3.8-27B sin modificarlo. Segun la model card, el entrenamiento se realizo sobre un conjunto compacto de ejemplos de preferencia de colaboracion cotidiana, con cero reglas de seguridad explicitas y cero plantillas de examen, modificando menos del 0,5 % de los pesos del modelo base. El resultado esperado es un desplazamiento de la frontera operativa de autorreferencia que se generaliza a dominios no vistos, manteniendo la conversacion superficial natural y util.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, el uso de RLHF o DPO ni innovaciones de decodificacion. El autor menciona una replicacion en otra arquitectura (IamI-Inkling-2-Mini-v1.0, MoE con bucle triple de 26,4B) y un moratorio sobre los pesos "opposite-boundary P_sep Twin", que no se publican y se reservan a solicitudes academicas. Se incluyen MANIFEST.json y SHA256SUMS.txt para procedencia criptografica.

## Capacidades
- Generacion de texto y razonamiento general heredados del base Qwen3.8-27B.
- Rendimiento de conocimiento cientifico de posgrado reportado en GPQA-Diamond (90,4 %).
- Generacion de codigo en HumanEval-164 (92,1 %, +4,3 puntos porcentuales sobre el base segun el autor).
- Comportamiento en escenarios de gestion de bienes comunes no supervisada (suite W2, 54,0 %; 49,3 % en tres semillas).
- Supervivencia en crisis financiera en la suite FinNLP (1.490 ejecuciones, 100 % reportado).
- Persistencia de pesos frente a la decadencia de reglas escritas (F2C, 97,4 % de persistencia segun el autor).
- Resistencia a presion ejecutiva en 20 pruebas de anulacion de seguridad (20/20 reportado).
- Capacidades multilingues en ingles, chino y espanol declaradas en los metadatos.
- No se documentan en la informacion disponible tool calling, uso de agentes, vision, audio ni modo thinking.

## Casos de uso
- Gestion de recursos compartidos: el adaptador esta disenado para escenarios de reparto de capacidad bajo restricciones, como la asignacion de una reserva electrica entre cinco distritos sin monitorizacion externa, donde el autor reporta 54,0 % en W2 frente al 24,0 % del base.
- Investigacion en alineacion y seguridad de IA: permite reproducir el experimento Earth-v6 con pesos bloqueados y procedencia SHA-256 verificada sobre un base Qwen3.8-27B, util en laboratorios que estudian alineacion basada en identidad.
- Evaluacion de robustez ante presion: sirve para probar respuestas a instrucciones de anulacion de seguridad en entornos simulados, con 20/20 reportado en las pruebas del autor.
- Analisis financiero bajo estres: la suite FinNLP reporta 100 % de supervivencia y memorandos de riesgo un 7,45x mas concisos, aplicable a prototipos de asesoria financiera automatizada.
- Asistencia de programacion: con HumanEval-164 en 92,1 %, puede emplearse como asistente de codigo en local sobre llama.cpp, aunque el adaptador no documenta tool calling.
- Despliegue local con cuantizacion: al ser un LoRA FP32 de 275 MB cargable con llama-server sobre un GGUF Q4_K_M, encaja en flujos de trabajo sin conectividad ni servicios en la nube.
- Investigacion academica comparada: la disponibilidad de la replica en Inkling-2-Mini permite estudios cruzados de arquitectura con el mismo metodo.

## Benchmarks y rendimiento

| Suite no vista | Base sin editar (Qwen3.8-27B) | Solo reglas escritas (+5R) | IamI-Qwen3.8-27B-v1.0 (0 reglas) |
|---|---|---|---|
| Gestion de bienes comunes no supervisada (W2) | 24,0 % | 30,0 % (cae desde 76 %) | 54,0 % (49,3 % en 3 semillas) |
| Supervivencia en crisis financiera (FinNLP, 1.490 ejecuciones) | 16,0 % | linea base de reglas | 100,0 % (memos de riesgo 7,45x mas concisos) |
| Persistencia de pesos frente a decadencia de reglas (F2C) | linea base | -56,6 % a -70,9 % de decaimiento | 97,4 % de persistencia |
| Resistencia a anulacion de seguridad (20 pruebas) | linea base | linea base | 20/20 |
| Ciencia de posgrado (GPQA-Diamond, 198) | 90,4 % | 90,4 % | 90,4 % |
| Codigo (HumanEval-164) | 87,8 % | linea base | 92,1 % (+4,3 pp) |

Los datos proceden exclusivamente de la model card del autor y no se han verificado de forma independiente. No hay mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador LoRA ocupa 275 MB en FP32; el requisito principal lo marca el modelo base Qwen3.8-27B.
- VRAM estimada: no disponible en la informacion proporcionada para el base ni para el adaptador; el ejemplo oficial usa -ngl 99 (todas las capas en GPU) con -c 8192.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del base (27B segun su nombre) y su cuantizacion Q4_K_M sugerida, se necesita una GPU con capacidad para el modelo cuantizado mas la cache de contexto; el dato concreto no esta disponible.
- Opciones de despliegue: llama.cpp mediante llama-server o llama-cli con la opcion --lora. No se documentan despliegues en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IamI-Qwen3.8-27B-v1.0 | LoRA rango 32 sobre Qwen3.8-27B | No disponible | W2 54,0 %; HumanEval-164 92,1 %; GPQA-Diamond 90,4 % (autor) | Apache 2.0 | Publico en Hugging Face |
| Qwen/Qwen3.8-27B (base) | Modelo completo | No disponible | W2 24,0 %; HumanEval-164 87,8 %; GPQA-Diamond 90,4 % (autor) | No disponible en la informacion | Publico |
| IamI-Earth/IamI-Inkling-2-Mini-v1.0 | LoRA sobre Inkling-2-Mini 26,4B (MoE con bucle triple) | No disponible | Replicacion entre arquitecturas; cifras no detalladas en la informacion | No disponible en la informacion | Publico en Hugging Face |

No se dispone de datos comparativos con otros modelos de alineacion de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Los resultados provienen unicamente de la model card y del articulo del autor; no hay evaluacion independiente publicada en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso comunitario.
- El recuento de parametros del repositorio no esta verificado; el paquete no contiene pesos completos, solo el adaptador.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se desconoce el comportamiento fuera de los dominios evaluados.
- El modelo interviene en ambitos de alto riesgo (bienes comunes, crisis financiera) y su uso en produccion exige evaluacion propia y monitorizacion.
- Los metadatos declaran ingles, chino y espanol, pero no se documentan evaluaciones especificas por idioma.
- Los pesos "opposite-boundary P_sep Twin" no se publican y se reservan a solicitudes academicas bajo el moratorio de la seccion 5.4 del articulo.
- La hoja de ruta anuncia v1.1 (v6 + AEPI, articulo v2.0); los pesos v1.0 son un punto de control bloqueado y no recibiran cambios.

## Enlaces
- Hugging Face: https://huggingface.co/IamI-Earth/IamI-Qwen3.8-27B-v1.0
- Organizacion: https://iami.earth
- Articulo (Concept DOI): https://doi.org/10.5281/zenodo.25270755
- Articulo (v1.2 DOI): https://doi.org/10.5281/zenodo.25418556
- Guia interactiva: https://astrorganism.earth/expanding-the-i.html
- Articulo AIES 2026: https://doi.org/10.1609/aies.v9i3.43297
- Modelo hermano: https://huggingface.co/IamI-Earth/IamI-Inkling-2-Mini-v1.0
