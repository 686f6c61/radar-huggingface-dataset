# Execute-AI/ExecuteAI-1-PRO

## Resumen

ExecuteAI-1 PRO es un modelo fundacional de tipo Mixture-of-Experts (MoE) de gran escala orientado a empresas reguladas europeas, desarrollado por ExecuteAI ApS (Copenhague, Dinamarca) y entrenado en el supercomputador EuroHPC LUMI-G (CSC Finlandia, AMD Instinct MI250X). El modelo se presenta como una alternativa "soberana" para industrias sujetas a marcos como el Reglamento de IA de la UE, GDPR, DORA, NIS2 y EHDS, con el argumento de evitar la exposicion a la legislacion estadounidense CLOUD Act.

Su propuesta diferencial no es solo de rendimiento, sino de cumplimiento normativo y seguridad: incorpora una capa criptografica post-cuantica (ML-KEM-1024, ML-DSA-87) y un registro de auditoria WORM con SHA3-384, junto con un "E-Frame Harness" determinista. El acceso se plantea mediante licencia empresarial, con despliegue on-premise o en nube soberana europea.

En el momento de redactar esta ficha no hay resultados de benchmarks independientes publicados: el propio autor indica que el modelo esta en proceso de incorporacion a evaluaciones de terceros (Artificial Analysis, COMPL-AI, EuroEval, LMArena, Stanford HELM Safety). La ficha refleja, por tanto, las especificaciones declaradas por el fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso de gran escala con "Deterministic E-Frame Harness" |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), danes (da), aleman (de), frances (fr), sueco (sv), noruego (no), neerlandes (nl), espanol (es) |
| Licencia | ExecuteAI Sovereign Enterprise License (licencia propietaria "other") |
| Formato de pesos | no disponible (libreria declarada: transformers; acceso mediante API y pesos dedicados bajo licencia empresarial) |

## Arquitectura y entrenamiento

ExecuteAI-1 PRO es un modelo de lenguaje de arquitectura Mixture-of-Experts dispersa de gran escala. El autor declara un componente adicional denominado "Deterministic E-Frame Harness", orientado a controles de cumplimiento deterministas, aunque no se detalla su funcionamiento interno ni su impacto en la inferencia.

El entrenamiento se realizo en el supercomputador EuroHPC LUMI-G (CSC Finlandia) sobre aceleradores AMD Instinct MI250X. El autor reporta 16 ejecuciones de produccion multi-nodo completadas, con escalado entre 24 y 112 nodos LUMI-G (hasta 896 GCD) y una eficiencia de escalado debil del 98,4%. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ocho idiomas europeos (en, da, de, fr, sv, no, nl, es).
- Orientacion declarada a cargas empresariales reguladas (banca, sanidad, energia, telecomunicaciones, legal y sector publico).
- Capa criptografica post-cuantica NIST (ML-KEM-1024, ML-DSA-87) y registro de auditoria WORM con SHA3-384.
- Controles de cumplimiento deterministas mediante el "E-Frame Harness".
- Residencia de datos 100% en la UE / on-premise (Layer 2), sin salida de datos del perimetro del cliente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Banca bajo DORA: despliegue on-premise en la VPC del cliente para asistentes internos de analisis documental y cumplimiento normativo, aprovechando la residencia de datos en la UE y el registro de auditoria WORM para trazabilidad regulatoria.
- Sanidad bajo EHDS: procesamiento de historiales y documentacion clinica dentro del perimetro del hospital, con la capa post-cuantica como argumento de seguridad a largo plazo frente a amenazas de descifrado futuro.
- Energia y telecomunicaciones bajo NIS2: clasificacion y resumen de alertas operativas en entornos OT/IT, con controles deterministas que facilitan la auditoria de decisiones del modelo.
- Sector legal y publico: redaccion asistida y analisis de expedientes multilingues (danes, sueco, noruego, neerlandes, aleman, frances, espanol), con la ventaja de cubrir idiomas nordicos poco representados en modelos generalistas.
- Evaluacion y pilotos empresariales: solicitud de una clave de API aislada para evaluacion antes de un despliegue dedicado, segun el flujo descrito por el autor en ExecuteAI Hub.
- Integracion via API compatible con endpoints: el tag `endpoints_compatible` sugiere compatibilidad con interfaces de inferencia estandar, lo que facilita la integracion en pipelines existentes (no se detalla el protocolo exacto).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo esta en proceso de incorporacion a Artificial Analysis, COMPL-AI, EuroEval, LMArena y Stanford HELM Safety, y que publicara las puntuaciones verificadas cuando finalicen las evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se han publicado parametros totales ni activos).
- GPU recomendadas: no disponible. El entrenamiento se realizo en AMD Instinct MI250X (LUMI-G); no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: on-premise, nube soberana europea o VPC del cliente (E-Frame Layer 2), con acceso mediante API o pesos dedicados bajo licencia empresarial. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ExecuteAI-1 PRO | no disponible (MoE) | no disponible | Propietaria (ExecuteAI Sovereign Enterprise License) | Acceso empresarial bajo solicitud |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Ausencia de benchmarks independientes publicados: todas las cifras de escalado y cumplimiento son declaraciones del fabricante.
- No se han divulgado parametros totales ni activos, longitud de contexto, datos de entrenamiento ni proceso de alineacion, lo que impide evaluar capacidad real y riesgos de alucinacion.
- Licencia propietaria: el uso comercial, la redistribucion de pesos y el despliegue estan sujetos a los terminos de ExecuteAI Sovereign Enterprise License; es necesario revisar el enlace de licencia antes de cualquier uso en produccion.
- Cobertura linguistica limitada a ocho idiomas europeos; no se declara soporte para otras lenguas.
- Riesgo de alucinacion no cuantificado: al no haber evaluaciones publicas de fidelidad ni de seguridad, no puede estimarse.
- Sesgos conocidos: no disponible.
- El acceso no es abierto (no hay descarga publica de pesos); requiere solicitud a traves de ExecuteAI Hub, lo que limita la reproducibilidad y la evaluacion independiente por parte de la comunidad.
- Los tags de cumplimiento (EU AI Act, GDPR, DORA, NIS2) son afirmaciones del autor; no constan certificaciones de terceros en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Execute-AI/ExecuteAI-1-PRO
- Web y vision tecnica: https://www.executeai.software/llm/
- Hub empresarial y acceso: https://hub.executeai.software
- Contacto: steffen@executeai.software (ExecuteAI ApS, Copenhague, Dinamarca)
