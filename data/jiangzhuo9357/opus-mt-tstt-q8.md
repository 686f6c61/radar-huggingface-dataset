# jiangzhuo9357/Opus-MT-tstt-q8

## Resumen

Opus-MT-tstt-q8 es un paquete de modelos de traduccion automatica neuronal derivados de la familia OPUS-MT de Helsinki-NLP, convertidos a un formato propietario `.tstt` con cuantizacion int8 para su ejecucion en el navegador sobre CPU mediante WebAssembly. El repositorio agrupa 24 pares de idiomas (12 en direccion hacia el ingles y 12 en direccion inversa), cada uno en un archivo independiente de entre 72 y 93 MB. El autor, jiangzhuo9357, no esta afiliado ni respaldado por el grupo de investigacion de la Universidad de Helsinki.

El problema que resuelve es la traduccion multilingue de baja latencia y sin dependencia de servidor: al ser modelos Marian compactos cuantizados a 8 bits y empaquetados para WebAssembly, pueden cargarse y ejecutarse localmente en el navegador del usuario, lo que elimina el coste de infraestructura y las implicaciones de privacidad de enviar texto a un servicio remoto. Los modelos base son los checkpoints originales de OPUS-MT, fijados a commits concretos y convertidos sin exportacion ni cuantizacion de terceros.

Es relevante porque ofrece una via practica de despliegue edge de traduccion neuronal para aplicaciones web, extensiones de navegador o entornos con conectividad limitada, aunque con las limitaciones de calidad propias de modelos Marian de ~77M de parametros y de la cuantizacion int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (familia OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (q8), formato `.tstt` |
| Idiomas soportados | 24 pares: ar, de, es, fr, hi, id, it, ja, ko, ru, th, vi, zh con el ingles en ambos sentidos |
| Licencia | per-file (Apache-2.0 en la mayoria; CC BY 4.0 en en→de; otros segun `LICENSE.md`) |
| Formato de pesos | `.tstt` (int8, para motor AhaOnAir con WebAssembly) |

## Arquitectura y entrenamiento

Cada archivo corresponde a un modelo Marian de traduccion neuronal, la arquitectura encoder-decoder de Transformer utilizada por OPUS-MT. No se trata de un modelo unico multitarea, sino de 24 checkpoints independientes, uno por par de idiomas, convertidos individualmente desde el checkpoint original de Helsinki-NLP en un commit fijado. La cuantizacion aplicada es int8, lo que reduce el tamano por archivo a aproximadamente 72-93 MB frente a los pesos originales en punto flotante.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si los modelos base emplearon tecnicas de ajuste como RLHF o DPO. Para esos detalles, la model card remite a las fichas originales de cada modelo OPUS-MT. La innovacion tecnica destacable de este repositorio es el empaquetado en `.tstt` para ejecucion en navegador sobre CPU via WebAssembly con el motor AhaOnAir, no un cambio en la arquitectura ni en el entrenamiento.

## Capacidades

- Traduccion automatica de texto entre 12 idiomas y el ingles, en ambos sentidos, mediante modelos dedicados por par.
- Ejecucion local en el navegador sobre CPU mediante WebAssembly, sin servidor ni GPU.
- Modelos compactos (~72-93 MB por par en int8), adecuados para carga bajo demanda.
- Soporte de tokens de prefijo de idioma en algunos pares (por ejemplo `>>ara<<`, `>>vie<<`, `>>cmn_Hans<<`).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue limitada a los 24 pares listados; no es un modelo multilingue general.

## Casos de uso

- Traduccion en el navegador sin servidor: una aplicacion web puede cargar el archivo `.tstt` del par deseado y traducir texto localmente en el cliente, evitando enviar contenido a un backend y reduciendo costes de infraestructura.
- Extensiones de navegador para lectura multilingue: traducir articulos o paginas en tiempo real en el dispositivo del usuario, con privacidad total al no salir el texto del equipo.
- Atencion al cliente en entornos con conectividad limitada: desplegar traduccion basica en kioscos o terminales sin conexion estable, usando los pares es↔en, fr↔en o de↔en segun el publico.
- Procesamiento de documentos confidenciales: traducir contratos, informes o notas clinicas en local para cumplir requisitos de residencia de datos, aceptando la calidad propia de un modelo Marian pequeno.
- Traduccion de contenido generado por usuarios en foros o chats: normalizar mensajes en varios idiomas hacia el ingles para moderacion o analisis posterior, con latencia baja al ejecutarse en CPU.
- Prototipado y demos educativas: ilustrar el funcionamiento de traduccion neuronal y cuantizacion int8 en un entorno WebAssembly sin infraestructura de GPU.
- Traduccion offline en aplicaciones de escritorio basadas en web (Electron, Tauri): integrar el motor AhaOnAir para ofrecer traduccion sin red en herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario previsto (ejecucion en CPU via WebAssembly); en GPU, cada modelo de ~77M de parametros en int8 ocuparia del orden de cientos de MB, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el diseno apunta a CPU en navegador.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna, aunque no es el caso de uso declarado.
- Opciones de despliegue: motor AhaOnAir con WebAssembly (formato `.tstt`); para los checkpoints originales de OPUS-MT pueden usarse las herramientas habituales de Marian/Hugging Face, no documentadas en esta ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Opus-MT-tstt-q8 | no disponible (~77M por par, inferido del tamano de archivo) | no disponible | per-file (mayoria Apache-2.0) | Hugging Face, formato `.tstt` |
| Helsinki-NLP/opus-mt-* (original) | ~77M por par | no disponible | Apache-2.0 / CC BY 4.0 segun par | Hugging Face, safetensors/PyTorch |
| NLLB-200 distilled 600M | 600M | no disponible | CC BY-NC 4.0 (no comercial) | Hugging Face |
| M2M-100 418M | 418M | no disponible | MIT | Hugging Face |

La ventaja de Opus-MT-tstt-q8 frente a los originales es el formato int8 listo para WebAssembly; frente a NLLB o M2M-100, su tamano mucho menor y su licencia permisiva en la mayoria de pares, a cambio de menor calidad y cobertura idiomatica.

## Limitaciones y advertencias

- La cuantizacion int8 puede degradar la calidad de traduccion respecto a los checkpoints originales en punto flotante.
- Modelos Marian de ~77M de parametros: calidad inferior a modelos neuronales grandes, especialmente en textos largos, dominios tecnicos o idiomas con morfologia compleja.
- Cobertura limitada a 24 pares de idiomas; no traduce entre dos idiomas no ingleses sin pasar por el ingles.
- La licencia es `per-file`: debe revisarse `LICENSE.md` y la licencia de cada par (Apache-2.0 en la mayoria, CC BY 4.0 en en→de) antes de uso comercial.
- El proyecto no esta afiliado ni respaldado por Helsinki-NLP; la responsabilidad de la conversion recae en el autor del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia publica de calidad.
- Riesgo de alucinacion y errores de traduccion en contenido sensible; no apto para traduccion jurada o medica sin revision humana.
- Dependencia del motor AhaOnAir y del formato `.tstt`, no estandar; la portabilidad a otras herramientas es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jiangzhuo9357/Opus-MT-tstt-q8
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Modelo base de ejemplo (ar→en): https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
