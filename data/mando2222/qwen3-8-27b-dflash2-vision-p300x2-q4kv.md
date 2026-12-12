# mando2222/qwen3.8-27b-dflash2-vision-p300x2-q4kv

## Resumen

`mando2222/qwen3.8-27b-dflash2-vision-p300x2-q4kv` es un paquete de despliegue (no un modelo entrenado desde cero) que sirve el modelo Qwen/Qwen3.8-27B sobre hardware Tenstorrent, concretamente en una configuracion p300x2 con cuatro chips Blackhole en paralelo tensorial de cuatro vias. Lo publica el usuario mando2222 y combina los pesos base de Qwen con un checkpoint de aceleracion especulativa DFlash2 de incoai, empaquetados con tt-model-manager 0.1.0 para su ejecucion mediante el plugin vLLM de Tenstorrent.

El objetivo es ofrecer un endpoint compatible con la API de OpenAI que soporte hasta ocho peticiones concurrentes mixtas de texto e imagen, hasta cuatro imagenes por peticion y una ventana de contexto de 262.144 tokens, con cache KV en Q4. La version `unified-v1.1-driftfix` corrige un fallo de corrupcion de salidas bajo concurrencia que afectaba a la version anterior y que se manifestaba como llamadas a herramientas malformadas en flujos de agentes.

Es relevante porque documenta un caso poco habitual: inferencia de un modelo de 27.000 millones de parametros con vision sobre aceleradores Tenstorrent en lugar de GPU, con metricas de validacion publicadas (54,48 tok/s de decodificacion en contexto corto y 6.679 tok/s de prefill). No es un modelo nuevo ni una variante de pesos original, sino un artefacto de serving reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con GatedDeltaNet (hibrida, segun referencias del model card), pesos base Qwen3.8-27B |
| Parametros totales | 27.000 millones (heredados de Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (260.340 validados) |
| Tipos de cuantizacion | Cache KV en Q4; cuantizacion de pesos no especificada |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints Hugging Face descargados por `tt-model pull --with-weights` (no incluidos en la imagen Docker) |
| Hardware objetivo | Tenstorrent p300x2 (4 chips Blackhole, 4-way tensor parallel) |
| Concurrencia maxima | 8 secuencias |
| Tamano del repositorio | 7,7 GB |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: distribuye un contenedor de serving para Qwen3.8-27B junto con el checkpoint especulativo DFlash2 de incoai. La arquitectura subyacente es un transformer con capas GatedDeltaNet (referidas como `qwen36` y `gdn_decode_step` en las notas de la version), lo que sugiere un diseno hibrido con estado recurrente lineal combinado con atencion. El despliegue usa paralelismo tensorial de cuatro vias sobre la malla `P150x4` de cuatro chips Blackhole.

La innovacion tecnica principal es DFlash2, una aceleracion especulativa sin perdida que se aplica automaticamente a peticiones greedy (temperatura 0) en cualquier longitud de prompt. Las peticiones con muestreo, logprobs, penalizaciones, restricciones o salida estructurada usan una via de decodificacion ordinaria ("plain lane") sin descartar parametros silenciosamente. La version v1.1 corrige dos fallos en el manejo de estado GatedDeltaNet bajo concurrencia: el scratch de prefill con B=1 sobrescribia el flag de validez del historial de convolucion empaquetado, y el remapeo de slots de vLLM movia el historial verbatim, provocando decodificacion sobre ventanas corruptas cuando una peticion cambiaba entre slots pares e impares. Tambien dimensiona los buckets de decodificacion desde la fila activa mas alta.

## Capacidades

- Generacion de texto y razonamiento, con niveles de esfuerzo configurables (`low`, `medium`, `high`/`xhigh`) mediante `chat_template_kwargs`.
- Vision: hasta cuatro imagenes por peticion, con paridad exacta de tokens de imagen (371 tokens) bajo modo greedy.
- Codigo: el ejemplo de quickstart genera funciones Python; soporta tool calling y function calling, validado con 4/4 en las pruebas funcionales.
- Agentes y razonamiento multi-paso: validado con 4 agentes en 8,4 s y 8 agentes en 15,9 s.
- Concurrencia mixta texto/imagen: hasta ocho peticiones simultaneas.
- Contexto largo: 262.144 tokens, con prueba de pool compartido Q4 de 8 prompts de 129.298 tokens al 98,4 % de ocupacion.
- Salida estructurada y restricciones, mediante la via plain lane.
- Aceleracion especulativa DFlash2 automatica solo en peticiones greedy.

## Casos de uso

- Atencion al cliente automatizada: el endpoint admite conversaciones multi-turno con hasta 262.144 tokens de contexto y ocho sesiones concurrentes, suficiente para mantener historial extenso por cliente sin truncar.
- Procesamiento de documentos con imagenes: hasta cuatro imagenes por peticion permiten extraer informacion de facturas, formularios o capturas en una sola llamada, con paridad exacta en modo greedy.
- Agentes autonomos con tool calling: las pruebas de 4 y 8 agentes concurrentes (8,4 s y 15,9 s) indican que el despliegue es viable para orquestacion multi-paso con llamadas a herramientas.
- Generacion de codigo en pipelines: la API compatible con OpenAI y el soporte de salida estructurada permiten integrarlo en herramientas tipo OpenCode o en CI/CD, usando la via plain lane cuando se requiera muestreo.
- Evaluacion de hardware alternativo: sirve como banco de pruebas reproducible para medir Tenstorrent frente a GPU en cargas de 27B con vision y contexto largo.
- Despliegue on-premise con privacidad: al ejecutarse en hardware dedicado y descargar los pesos al cache local, encaja en entornos donde los datos no pueden salir a la nube.
- Investigacion en decodificacion especulativa: la separacion entre via DFlash y via plain permite comparar latencia y fidelidad en la misma maquina.

## Benchmarks y rendimiento

Validacion final de `unified` sobre cuatro chips Blackhole p300c, firmware 19.15.0.0:

| Metrica | Resultado |
|---|---|
| Funcional / herramientas / razonamiento | 10/10; 4/4; 18/18 en xhigh/medium/low |
| Decodificacion (contexto corto) | 54,48 tok/s |
| Decodificacion (contexto largo) | 80,59 tok/s |
| Prefill | 6.679,3 tok/s |
| Contexto validado | 260.340 tokens |
| Concurrencia de agentes | 4 en 8,4 s; 8 en 15,9 s |
| Vision con DFlash | 49,472 tok/s |
| Vision via plain | 31,503 tok/s (1,570x respecto a DFlash; +2,56 % frente a referencia standalone de 30,717 tok/s) |
| Paridad greedy exacta | 371 tokens de imagen, 384 de texto, y todas las salidas concurrentes 4/8 |
| Pool compartido Q4 | 8 prompts de 129.298 tokens al 98,4 % de ocupacion |
| Comparativa v1.1 vs v1 | Diferencia dentro del ruido (<1 %): DFlash 57,9 / 51,6 tok/s corto/largo, prefill 6.583 tok/s a 7K |

Prueba de corrupcion bajo concurrencia v1.1: 0 corrupciones en 42, 73, 124 y 145 salidas para 1/2/6/8 clientes escalonados, y 0/72 en rondas sincronizadas con victima y unidor.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2 con cuatro chips Blackhole (malla `P150x4`). No se ejecuta en GPU convencional ni en CPU.
- Memoria: no se publica VRAM ni HBM exacta; el pool KV Q4 soporta 8 prompts de 129.298 tokens al 98,4 % de ocupacion.
- GPU recomendadas: no aplica; no hay soporte documentado para A100, H100 ni RTX 4090.
- Consumer GPU: no es posible.
- Despliegue: `tt-model pull` y `tt-model serve`, con servidor compatible OpenAI en el puerto 20000. El primer arranque compila kernels y tarda varios minutos.
- Rendimiento: 54,48 tok/s de decodificacion corta, 80,59 tok/s larga, 6.679 tok/s de prefill; en via plain con muestreo, aproximadamente 20-30 tok/s para un usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-27B + DFlash2) | 27B | 262.144 | Tenstorrent p300x2 | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B | 27B | no disponible | GPU convencional | no disponible | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | 27B | no disponible | GPU convencional (checkpoint especulativo) | no disponible | Hugging Face |
| changh95/qwen3.8-27b-p300x2 | 27B | no disponible | Tenstorrent p300x2 | no disponible | Hugging Face (referencia sin especulacion) |

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole; no hay ruta de ejecucion en GPU ni en CPU.
- DFlash2 solo funciona con peticiones greedy; el muestreo cae a la via plain, con una caida de rendimiento notable (20-30 tok/s frente a 54-80 tok/s).
- El endpoint es sincrono y la cache de prefijos esta deshabilitada, lo que limita la reutilizacion en cargas con prompts repetidos.
- La version `unified-v1` corrompia aproximadamente el 32 % de las salidas en pruebas de 6 clientes escalonados; es imprescindible usar v1.1 o superior.
- El plugin vLLM sustituye `--generation-config auto` por `vllm`, descartando los valores por defecto del modelo; sin restaurarlos (temperatura 1.0, top_k 20, top_p 0.95) aparecen tokens sueltos en chino y cirilico.
- El template de chat por defecto usa `reasoning_effort: xhigh`; el paquete lo baja a `medium`, lo que puede alterar el comportamiento esperado si no se ajusta por peticion.
- Licencia no declarada: no se puede confirmar el uso comercial ni las obligaciones de atribucion.
- Idiomas soportados no documentados; el aviso sobre tokens en chino y cirilico sugiere riesgos de mezcla idiomatica con muestreo mal configurado.
- Sin datos de sesgos ni de tasas de alucinacion publicados; el repositorio tiene 0 descargas, por lo que la validacion externa es practicamente nula.
- OpenCode solo envia temperatura si la entrada del proveedor declara `"temperature": true`, lo que puede desviar peticiones a la via plain de forma inadvertida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mando2222/qwen3.8-27b-dflash2-vision-p300x2-q4kv
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint especulativo DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Referencia sin especulacion en p300x2: https://huggingface.co/changh95/qwen3.8-27b-p300x2
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
